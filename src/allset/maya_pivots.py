# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya transform pivots on Blender objects: rotatePivot, scalePivot, rotatePivotTranslate, scalePivotTranslate,
rotateAxis and shear (the one place that reads and writes them; design: docs/pivots_design.md).

Maya's local matrix of a transform (column vectors, Autodesk's xform / transform node docs read right to left)::

    M = T(t) T(rpt) T(rp) R Ra T(-rp) T(spt) T(sp) Sh S T(-sp)

Storage (custom properties on the Object, Maya axes, lengths in Blender units, rotateAxis in degrees)::

    allset_rotatePivot  allset_scalePivot  allset_rotatePivotTranslate  allset_scalePivotTranslate
    allset_rotateAxis   allset_shear (xy, xz, yz)

``allset_pivot_g`` (16 floats) marks an object that uses this model ("pivot model") and holds G, the matrix from
Maya's object space to the Blender data (mesh points, children's parent inverse); ``allset_pivot_dl`` the
``delta_location`` the last ``sync`` wrote. Blender's own channels stay Maya's translate / rotate / scale. An object
without the model is read the kit's older way (one pivot: the Blender origin, ``delta_location`` = rotatePivot +
rotatePivotTranslate, ``cmds_shim.pivot_vector``): ``values`` derives the six attributes from it, and the first edit
through this module turns it into a model object with the same world matrix and data.

How Blender reproduces M (``sync``): the data is stored relative to the scale pivot (G = B^-1 M at the time of the
edit, B = Blender's basis), ``delta_location`` = rotatePivot + rotatePivotTranslate, and the remaining term
R Ra (spt + sp - rp), which turns with the object, comes from a Pivot constraint "allset_pivot" (no target, offset
= -(that vector), always active) placed first in the stack, so rotation keys, the Rotate tool and drivers stay exact.
Keyed pivots: drivers on ``delta_location`` and the constraint's offset read the keyed properties.

API for other modules (Maya attribute long names; values in Maya axes, Blender units, degrees):

    ATTRS / SHORT / SCALARS          attribute names (compound, short, scalar plugs -> (compound, index))
    has_model(ob)                    ob uses the pivot model
    get(ob, attr)                    -> (x, y, z) of a compound attribute (legacy objects: derived)
    set(ob, preserve=False, **vals)  rotatePivot=(..), shear=(..) ...; preserve: Maya's xform -p (pivots keep the
                                     world matrix through the translates, rotateAxis through rotate)
    maya_local(ob) / maya_world(ob)  4x4 Blender-axes matrices (Maya's matrix / worldMatrix)
    set_maya_world(ob, m)            translate / rotate / scale / shear for a Maya world matrix, pivots kept
    world_rotate_pivot(ob) / world_scale_pivot(ob)   Blender-axes points (xform -q -ws -rp / -sp)
    set_pivots(ob, point, which="both"|"rp"|"sp", world=True, relative=False, preserve=True)
    rotate_about(ob, world_point, change) / scale_about(ob, world_point, change)   Maya rotate / scale -p
    freeze(ob, frame, w_old, t, r, s) / reset(ob) / zero(ob) / center(ob)
    key(ob, attr, index, frame, value=None)            setKeyframe on a pivot attribute
"""

_pyset = set        # the built-in set type (this module defines its own set())
import math

import bpy
from mathutils import Euler, Matrix, Vector

ATTRS = ("rotatePivot", "scalePivot", "rotatePivotTranslate", "scalePivotTranslate", "rotateAxis", "shear")
SHORT = {"rp": "rotatePivot", "sp": "scalePivot", "rpt": "rotatePivotTranslate", "spt": "scalePivotTranslate",
         "ra": "rotateAxis", "sh": "shear"}
_XYZ = "XYZ"
SCALARS = {}
for _long, _short in (("rotatePivot", "rp"), ("scalePivot", "sp"), ("rotatePivotTranslate", "rpt"),
                      ("scalePivotTranslate", "spt"), ("rotateAxis", "ra")):
    for _i, _a in enumerate(_XYZ):
        SCALARS[_long + _a] = (_long, _i)
        SCALARS[_short + _a.lower()] = (_long, _i)
for _i, (_long, _short) in enumerate((("shearXY", "shxy"), ("shearXZ", "shxz"), ("shearYZ", "shyz"))):
    SCALARS[_long] = ("shear", _i)
    SCALARS[_short] = ("shear", _i)
LENGTHS = ("rotatePivot", "scalePivot", "rotatePivotTranslate", "scalePivotTranslate")
PREFIX = "allset_"
G_PROP = "allset_pivot_g"
DL_PROP = "allset_pivot_dl"
FOLLOW_PROP = "allset_pivot_follow"      # synced by the handler (no constraint could do it)
CON_NAME = "allset_pivot"
ORIGIN_PROP = "allset_pivot_origin"      # a locator's localPosition (Maya axes, BU): where the Blender origin sits
EPS = 1e-9
_BAKE = {'MESH', 'CURVE', 'SURFACE', 'LATTICE', 'META'}


def prop_name(attr):
    return PREFIX + attr


def attr_of_prop(name):
    """Maya attribute of a storage property name (``allset_rotatePivot`` -> rotatePivot), else None."""
    if name.startswith(PREFIX) and name[len(PREFIX):] in ATTRS:
        return name[len(PREFIX):]
    return None


def resolve(name):
    """(compound attribute, index or None) for a Maya plug name (long / short / scalar), else None."""
    if name in ATTRS:
        return name, None
    if name in SHORT:
        return SHORT[name], None
    if name in SCALARS:
        return SCALARS[name]
    return None


# --- axes -----------------------------------------------------------------------------------------------------------

def _C():
    """Maya axes -> Blender axes (3x3): the kit's Y-up display rotation, identity with Z-up."""
    from . import axis_display
    return Matrix.Rotation(math.pi / 2, 3, 'X') if axis_display.on() else Matrix.Identity(3)


def _to_b(v):
    return _C() @ Vector(v)


def _to_m(v):
    return _C().transposed() @ Vector(v)


def _ra_b(ra_deg):
    m = Euler([math.radians(a) for a in ra_deg], 'XYZ').to_matrix()      # Maya rotateAxis: always xyz
    c = _C()
    return c @ m @ c.transposed()


def _sh_b(sh):
    xy, xz, yz = sh
    m = Matrix(((1.0, xy, xz), (0.0, 1.0, yz), (0.0, 0.0, 1.0)))
    c = _C()
    return c @ m @ c.transposed()


def _rest(ob):
    from . import axis_display
    return axis_display.rest_offset(ob)


def _rot_b(ob):
    """Blender rotation matrix of ``ob``'s rotation channels (delta rotation included)."""
    mode = ob.rotation_mode
    if mode == 'QUATERNION':
        rot = ob.rotation_quaternion.normalized().to_matrix()
        drot = ob.delta_rotation_quaternion.normalized().to_matrix()
    elif mode == 'AXIS_ANGLE':
        a = ob.rotation_axis_angle
        rot = Matrix.Rotation(a[0], 3, Vector(a[1:]).normalized() if Vector(a[1:]).length else Vector((0, 0, 1)))
        drot = ob.delta_rotation_quaternion.normalized().to_matrix()
    else:
        rot = Euler(ob.rotation_euler, mode).to_matrix()
        drot = Euler(ob.delta_rotation_euler, mode).to_matrix()
    return drot @ rot


def _scale_b(ob):
    return Vector([ob.scale[i] * ob.delta_scale[i] for i in range(3)])


def _set_rot_b(ob, m):
    """Rotation channels for the Blender rotation matrix ``m`` (deltas left as they are: the kit keeps them 0)."""
    mode = ob.rotation_mode
    q = m.to_quaternion()
    if mode == 'QUATERNION':
        ob.rotation_quaternion = q
    elif mode == 'AXIS_ANGLE':
        axis, angle = q.to_axis_angle()
        ob.rotation_axis_angle = (angle, *axis)
    else:
        ob.rotation_euler = m.to_euler(mode, ob.rotation_euler)


# --- the transform in Blender axes ---------------------------------------------------------------------------------

class Xf:
    """Maya transform values in Blender axes (lengths in BU): t, R (Maya rotate), Ra, Sh, S (3x3), rp, sp, rpt, spt."""
    __slots__ = ("t", "R", "Ra", "Sh", "S", "rp", "sp", "rpt", "spt")

    def linear(self):
        return self.R @ self.Ra @ self.Sh @ self.S

    def rot_space(self, x):
        """Point ``x`` of object space in the rotate pivot's space (after scale, shear and the scale pivot)."""
        return self.spt + self.sp + self.Sh @ self.S @ (x - self.sp)

    def c0(self):
        """The rotate pivot in the parent's space (t + rpt + rp)."""
        return self.t + self.rpt + self.rp

    def apply(self, x):
        return self.c0() + self.R @ self.Ra @ (self.rot_space(x) - self.rp)

    def matrix(self):
        lin = self.linear()
        m = lin.to_4x4()
        m.translation = self.apply(Vector((0.0, 0.0, 0.0)))
        return m

    def rp_point(self):
        """Object-space point that lands on the rotate pivot."""
        return self.sp + (self.Sh @ self.S).inverted_safe() @ (self.rp - self.spt - self.sp)


def _channels(ob):
    """(t, R, S) of ``ob``'s Blender channels as Maya's translate / rotate / scale matrices (Blender axes); a camera /
    light rest turn (``axis_display.rest_offset``) is taken out of R."""
    off = _rest(ob)
    rb = _rot_b(ob)
    sb = Matrix.Diagonal(_scale_b(ob))
    if off:
        rx = Matrix.Rotation(-off, 3, 'X')
        r = rb @ rx
        s = rx.transposed() @ sb @ rx
    else:
        r, s = rb, sb
    return Vector(ob.location), r, s


def _legacy_pv(ob):
    from .command_line import cmds_shim
    return cmds_shim.pivot_vector(ob)


def _legacy_g(ob):
    off = _rest(ob)
    g = Matrix.Translation(-_legacy_pv(ob))
    return g @ Matrix.Rotation(-off, 4, 'X') if off else g


def _read(ob, attr, default=(0.0, 0.0, 0.0)):
    v = ob.get(prop_name(attr))
    if v is None:
        return tuple(default)
    try:
        return tuple(float(x) for x in v)
    except TypeError:
        return tuple(default)


def _drivers(ob, path):
    ad = ob.animation_data
    if ad is None:
        return []
    return [d for d in ad.drivers if d.data_path == path]


def _driven(ob):
    return bool(_drivers(ob, "delta_location"))


def _stale(ob):
    if _driven(ob):
        return False
    rec = ob.get(DL_PROP)
    if rec is None:
        return True
    return (Vector(tuple(rec)) - Vector(ob.delta_location)).length > 1e-5


def _drop(ob):
    """Forget the model (a pivot edit made the old way overwrote ``delta_location``)."""
    for k in (G_PROP, DL_PROP, FOLLOW_PROP, ORIGIN_PROP, *(prop_name(a) for a in ATTRS)):
        if k in ob.keys():
            del ob[k]
    con = ob.constraints.get(CON_NAME)
    if con is not None:
        ob.constraints.remove(con)


def is_pivot_constraint(con):
    """The kit's own Pivot constraint of a model object (part of the transform, no Maya constraint node)."""
    return getattr(con, "type", None) == 'PIVOT' and con.name == CON_NAME


def has_model(ob):
    """``ob`` keeps Maya's six pivot attributes itself (an edit through this module made it so)."""
    try:
        if G_PROP not in ob.keys():
            return False
    except (AttributeError, TypeError):
        return False
    return not _stale(ob)


def _cleanup(ob):
    """Forget a stale model (``delta_location`` rewritten the older way): its properties and Pivot constraint."""
    try:
        if G_PROP in ob.keys() and _stale(ob):
            _drop(ob)
    except (AttributeError, TypeError):
        pass


def _g(ob):
    if has_model(ob):
        v = list(ob[G_PROP])
        return Matrix([v[0:4], v[4:8], v[8:12], v[12:16]])
    return _legacy_g(ob)


def xf(ob):
    """The ``Xf`` of ``ob`` now (model properties, or derived from the kit's single pivot)."""
    x = Xf()
    x.t, x.R, x.S = _channels(ob)
    if has_model(ob):
        x.rp = _to_b(_read(ob, "rotatePivot"))
        x.sp = _to_b(_read(ob, "scalePivot"))
        x.rpt = _to_b(_read(ob, "rotatePivotTranslate"))
        x.spt = _to_b(_read(ob, "scalePivotTranslate"))
        x.Ra = _ra_b(_read(ob, "rotateAxis"))
        x.Sh = _sh_b(_read(ob, "shear"))
        return x
    off = _rest(ob)
    pv = _legacy_pv(ob)
    if off:
        pv = Matrix.Rotation(off, 3, 'X') @ pv
    x.rp = Vector(pv)
    x.sp = Vector(pv)
    x.rpt = Vector(ob.delta_location) - pv
    x.spt = Vector((0.0, 0.0, 0.0))
    x.Ra = Matrix.Identity(3)
    x.Sh = Matrix.Identity(3)
    return x


def _maya_vals(x):
    """Storage values (Maya axes) of an ``Xf``'s pivot attributes."""
    c = _C()
    ra = (c.transposed() @ x.Ra @ c).to_euler('XYZ')
    sh = c.transposed() @ x.Sh @ c
    return {"rotatePivot": tuple(_to_m(x.rp)), "scalePivot": tuple(_to_m(x.sp)),
            "rotatePivotTranslate": tuple(_to_m(x.rpt)), "scalePivotTranslate": tuple(_to_m(x.spt)),
            "rotateAxis": tuple(math.degrees(a) for a in ra), "shear": (sh[0][1], sh[0][2], sh[1][2])}


def get(ob, attr):
    """Maya values (Maya axes, BU, degrees) of compound pivot attribute ``attr`` (long or short name)."""
    attr = SHORT.get(attr, attr)
    if has_model(ob):
        return _read(ob, attr)
    return _maya_vals(xf(ob))[attr]


# --- Blender state from the attributes ------------------------------------------------------------------------------

def _frame(ob):
    """Parent frame of ``ob``: the matrix taking Maya's local matrix to world (an object without the model: the kit's
    own, constraints included)."""
    from .command_line import cmds_shim
    if not has_model(ob):
        return cmds_shim._frame_blender(ob)
    if ob.parent is None:
        return Matrix.Identity(4)
    if ob.parent_type == 'OBJECT':
        return ob.parent.matrix_world @ ob.matrix_parent_inverse
    return cmds_shim._frame_blender(ob)


def maya_local(ob):
    if has_model(ob):
        return xf(ob).matrix()
    from .command_line import cmds_shim
    return cmds_shim.maya_local(ob)


def maya_world(ob):
    """Maya's worldMatrix: Blender's world matrix through G (constraints and drivers on the object included)."""
    if has_model(ob):
        return ob.matrix_world @ _g(ob)
    from .command_line import cmds_shim
    return cmds_shim.maya_world(ob)


def world_rotate_pivot(ob):
    return maya_world(ob) @ xf(ob).rp_point()


def world_scale_pivot(ob):
    return maya_world(ob) @ xf(ob).sp


def _is_identity(m, eps=1e-9):
    n = len(m)
    return all(abs(m[i][j] - (1.0 if i == j else 0.0)) < eps for i in range(n) for j in range(n))


def _apply_data_change(ob, d):
    """Blender data coordinates change by ``d`` (new = d @ old): mesh points and the children's parent inverse."""
    if _is_identity(d):
        return
    if ob.type in _BAKE and ob.data is not None:
        from .operators import freeze, prim_history
        listed = prim_history.listed_node(ob)[1] is not None
        freeze.bake_into_data(ob, d, preserve_normals=False)
        prim_history.keep_listed(ob, listed)
    for ch in ob.children:
        if ch.parent_type == 'OBJECT':
            ch.matrix_parent_inverse = d @ ch.matrix_parent_inverse


def _animated(ob):
    from . import compat
    names = {'["%s"]' % prop_name(a) for a in LENGTHS}
    return any(fc.data_path in names for fc in compat.id_fcurves(ob))


def _write_props(ob, x):
    for k, v in _maya_vals(x).items():
        ob[prop_name(k)] = [float(c) for c in v]


def _con(ob, create):
    con = ob.constraints.get(CON_NAME)
    if con is None and create:
        con = ob.constraints.new('PIVOT')
        con.name = CON_NAME
        con.show_expanded = False
    if con is not None:
        con.rotation_range = 'ALWAYS_ACTIVE'
        con.owner_space = 'WORLD' if ob.parent is None else 'LOCAL'
        idx = list(ob.constraints).index(con)
        if idx:
            ob.constraints.move(idx, 0)
    return con


def _remove_drivers(ob):
    for path in ("delta_location",):
        if _drivers(ob, path):
            ob.driver_remove(path)
    con = ob.constraints.get(CON_NAME)
    if con is not None:
        try:
            con.driver_remove("offset")
        except TypeError:
            pass


def _set_driver(fc_owner, path, index, expr, vars_):
    fc = fc_owner.driver_add(path, index)
    d = fc.driver
    d.type = 'SCRIPTED'
    for v in list(d.variables):
        d.variables.remove(v)
    for name, idb, dpath in vars_:
        v = d.variables.new()
        v.name = name
        v.type = 'SINGLE_PROP'
        v.targets[0].id_type = 'OBJECT'
        v.targets[0].id = idb
        v.targets[0].data_path = dpath
    d.expression = expr
    for m in fc.modifiers:
        fc.modifiers.remove(m)


def _num(v):
    return repr(float(v))


def _drive(ob, x, g, sb):
    """Keyed pivots: ``delta_location`` and the constraint's offset follow the properties through drivers."""
    c = _C()
    con = _con(ob, True)
    for i in range(3):
        m = max(range(3), key=lambda j: abs(c[i][j]))
        s = "-" if c[i][m] < 0 else ""
        vars_ = [(n, ob, '["%s"][%d]' % (prop_name(a), m))
                 for n, a in (("a", "rotatePivot"), ("b", "scalePivot"), ("c", "rotatePivotTranslate"),
                              ("d", "scalePivotTranslate"))]
        k = f"{s}(c+a)"
        w = f"{s}(d+b-a)"
        z = f"({s}b+{_num(g[i])})"
        _set_driver(ob, "delta_location", i, f"{k}+{w}-{_num(sb[i])}*{z}", vars_)
        _set_driver(con, "offset", i, f"-({w}-k*{z})", vars_ + [("k", ob, "scale[%d]" % i)])


def sync(ob, x=None, rebake=True):
    """Write the pivot attributes ``x`` (an ``Xf``; None: the current ones) to ``ob`` and make Blender's state give
    Maya's matrix: data / children re-expressed for the new G (``rebake``), ``delta_location``, the Pivot
    constraint or the drivers."""
    _cleanup(ob)
    if x is None:
        x = xf(ob)
    g_old = _g(ob)
    _write_props(ob, x)
    t, rb_maya, s_maya = x.t, x.R, x.S
    rb = _rot_b(ob)
    sbv = _scale_b(ob)
    off = _rest(ob)
    rx = Matrix.Rotation(-off, 3, 'X') if off else Matrix.Identity(3)
    if rebake or G_PROP not in ob.keys():
        dl = x.rpt + x.rp + x.R @ x.Ra @ (x.spt + x.sp - x.rp)
        b = Matrix.Translation(t + dl) @ (rb @ Matrix.Diagonal(sbv)).to_4x4()
        g = b.inverted_safe() @ x.matrix()
        if ORIGIN_PROP in ob.keys():          # a locator's localPosition: the Blender origin sits on that point
            g.translation = -(g.to_3x3() @ _to_b(tuple(ob[ORIGIN_PROP])))
        _apply_data_change(ob, g @ g_old.inverted_safe())
    else:
        g = g_old
    ob[G_PROP] = [g[i][j] for i in range(4) for j in range(4)]
    k = x.rpt + x.rp
    w = rx @ x.Ra @ (x.spt + x.sp - x.rp)
    z = g.to_3x3() @ x.sp + g.translation
    v = Vector([w[i] - sbv[i] * z[i] for i in range(3)])
    parent_ok = ob.parent is None or ob.parent_type == 'OBJECT'
    positive = sbv[0] * sbv[1] * sbv[2] > 0
    plain = _is_identity(x.Ra) and _is_identity(x.Sh) and not off
    if FOLLOW_PROP in ob.keys():
        del ob[FOLLOW_PROP]
    if _animated(ob) and plain and parent_ok and positive:
        _drive(ob, x, g.translation, sbv)
        ob[DL_PROP] = list(ob.delta_location)
        _note_sig(ob)
        _note_follow(ob)
        return
    _remove_drivers(ob)
    if v.length < 1e-7:
        con = ob.constraints.get(CON_NAME)
        if con is not None:
            ob.constraints.remove(con)
        dl = k
    elif parent_ok and positive:
        con = _con(ob, True)
        con.offset = -v
        dl = k + v
    else:
        con = ob.constraints.get(CON_NAME)
        if con is not None:
            ob.constraints.remove(con)
        dl = k + rb @ v
        ob[FOLLOW_PROP] = True
    ob.delta_location = dl
    ob[DL_PROP] = list(dl)
    _note_sig(ob)
    _note_follow(ob)


def _sig(ob):
    return [*ob.rotation_euler, *ob.rotation_quaternion, *ob.scale, *ob.delta_scale, float(ob.parent is None)]


def _note_sig(ob):
    ob["allset_pivot_sig"] = _sig(ob)


def follow(ob):
    """Re-sync an object whose pivot term no constraint can give (a mirrored scale, rotateAxis / shear with a
    non-uniform scale): called after commands and by the depsgraph handler."""
    _cleanup(ob)
    if not has_model(ob):
        return False
    sig = ob.get("allset_pivot_sig")
    if sig is not None and len(sig) == len(_sig(ob)) and all(abs(a - b) < 1e-9 for a, b in zip(sig, _sig(ob))):
        return False
    x = xf(ob)
    needs = (ob.get(FOLLOW_PROP) or not (_is_identity(x.Ra) and _is_identity(x.Sh)) or ORIGIN_PROP in ob.keys()
             or _driven(ob))
    con = ob.constraints.get(CON_NAME)
    if con is not None and con.owner_space != ('WORLD' if ob.parent is None else 'LOCAL'):
        needs = True
    if not needs:
        _note_sig(ob)
        return False
    sync(ob, x, rebake=not _driven(ob))
    return True


def local_position(ob):
    """A locator's localPosition (Maya axes, BU) kept by the model, else None."""
    if has_model(ob) and ORIGIN_PROP in ob.keys():
        return tuple(float(v) for v in ob[ORIGIN_PROP])
    return None


def set_local_position(ob, value):
    """A locator's localPosition (Maya axes, BU): the shape (Blender's origin) moves, the transform doesn't."""
    x = ensure(ob)
    ob[ORIGIN_PROP] = [float(v) for v in value]
    sync(ob, x)


def ensure(ob):
    """Turn ``ob`` into a model object (same world matrix and data); returns its ``Xf``."""
    _cleanup(ob)
    x = xf(ob)
    if not has_model(ob):
        sync(ob, x, rebake=True)
    return x


# --- edits ---------------------------------------------------------------------------------------------------------

def _set_t(ob, x):
    ob.location = x.t


def set(ob, preserve=False, **vals):  # noqa: A001  (Maya's setAttr / xform naming)
    """Set pivot attributes (Maya names, Maya axes, BU, degrees): ``set(ob, rotatePivot=(1, 0, 0))``. ``preserve``
    (Maya xform -p): rotatePivot / scalePivot changes go into the translates, a rotateAxis change into rotate."""
    x = ensure(ob)
    for name, value in vals.items():
        attr = SHORT.get(name, name)
        if attr not in ATTRS:
            raise KeyError(name)
        value = tuple(float(v) for v in value)
        if attr == "rotatePivot":
            new = _to_b(value)
            if preserve:
                x.rpt = x.rpt - (Matrix.Identity(3) - x.R @ x.Ra) @ (new - x.rp)
            x.rp = new
        elif attr == "scalePivot":
            new = _to_b(value)
            if preserve:
                x.spt = x.spt - (Matrix.Identity(3) - x.Sh @ x.S) @ (new - x.sp)
            x.sp = new
        elif attr == "rotatePivotTranslate":
            x.rpt = _to_b(value)
        elif attr == "scalePivotTranslate":
            x.spt = _to_b(value)
        elif attr == "rotateAxis":
            new = _ra_b(value)
            if preserve:
                _set_rotate(ob, x, x.R @ x.Ra @ new.inverted_safe())
            x.Ra = new
        else:
            x.Sh = _sh_b(value)
    sync(ob, x)
    return x


def _set_rotate(ob, x, r_maya):
    """Rotate channels for Maya rotation ``r_maya`` (Blender axes), the rest turn put back."""
    off = _rest(ob)
    rb = r_maya @ Matrix.Rotation(off, 3, 'X') if off else r_maya
    _set_rot_b(ob, rb)
    x.R = r_maya


def set_component(ob, attr, index, value):
    """setAttr of one component (Maya axes / units already converted to BU, degrees)."""
    cur = list(get(ob, attr))
    cur[index] = float(value)
    set(ob, **{attr: cur})


def rotate_pivot_object(ob):
    """``xform -q -os -rp``: the object-space point under the rotate pivot (Maya axes): the inverse of the rotate
    pivot's space, sp + (Sh S)^-1 (rp - spt - sp)."""
    x = ensure(ob)
    k = (x.Sh @ x.S).inverted_safe()
    return tuple(_to_m(x.sp + k @ (x.rp - x.spt - x.sp)))


def set_pivots(ob, point, which="both", world=True, relative=False, preserve=True, object_space=False):
    """Move rotate and / or scale pivot. ``world``: ``point`` is a world point (Blender axes, BU) and the pivots land on
    it the way Maya's ``xform -ws -piv`` / ``move obj.rotatePivot`` does (scale pivot: the object-space point under it,
    rotate pivot: that point in the rotate pivot's space); else the attribute values (``xform -piv``), or with
    ``object_space`` (``xform -os -rp``) the object-space point, the rotate pivot then being that point in its own space
    (Maya 2027: ``xform -os -rp 0.5 0.5 0`` on a cube scaled 1 2 1 sets rotatePivot 0.5 1 0). ``relative``:
    ``point`` is an offset (world: from the pivot's world position)."""
    x = ensure(ob)
    point = Vector(point)
    vals = {}
    if not world and object_space and which in ("both", "rp"):
        obj = (Vector(_to_b(rotate_pivot_object(ob))) + point) if relative else point
        vals["rotatePivot"] = tuple(_to_m(x.rot_space(obj)))
        if which == "rp":
            return set(ob, preserve=preserve, **vals)
        which = "sp"
    if world:
        if relative:
            base = world_rotate_pivot(ob) if which in ("both", "rp") else world_scale_pivot(ob)
            point = base + point
        p = _frame(ob).inverted_safe() @ point
        obj = x.matrix().inverted_safe() @ p
        if which in ("both", "sp"):
            vals["scalePivot"] = tuple(_to_m(obj))
        if which in ("both", "rp"):
            vals["rotatePivot"] = tuple(_to_m(x.rot_space(obj)))
    else:
        if which in ("both", "sp"):
            vals["scalePivot"] = tuple(_to_m((x.sp + point) if relative else point))
        if which in ("both", "rp"):
            vals["rotatePivot"] = tuple(_to_m((x.rp + point) if relative else point))
    return set(ob, preserve=preserve, **vals)


def rotate_about(ob, world_point, change):
    """Maya ``rotate -p``: run ``change()`` (new rotate values) with ``world_point`` (Blender axes) held still: the turn's
    offset goes into rotatePivotTranslate."""
    x = ensure(ob)
    p = _frame(ob).inverted_safe() @ Vector(world_point)
    r_old, c0 = x.R.copy(), x.c0()
    change()
    x.t, x.R, x.S = _channels(ob)
    turn = x.R @ r_old.inverted_safe()
    x.rpt = x.rpt + (p + turn @ (c0 - p) - c0)
    sync(ob, x)


def scale_about(ob, world_point, change):
    """Maya ``scale -p``: run ``change()`` (new scale values) with ``world_point`` held still: the offset goes into
    scalePivotTranslate."""
    x = ensure(ob)
    p = _frame(ob).inverted_safe() @ Vector(world_point)
    lin_old, k_old, c0 = x.linear(), x.Sh @ x.S, x.c0()
    u = x.spt + x.sp - x.rp
    change()
    x.t, x.R, x.S = _channels(ob)
    lin, k = x.linear(), x.Sh @ x.S
    eye = Matrix.Identity(3)
    d = (x.R @ x.Ra).inverted_safe() @ ((eye - lin @ lin_old.inverted_safe()) @ (p - c0)) \
        + (k @ k_old.inverted_safe() - eye) @ u
    x.spt = x.spt + d
    sync(ob, x)


def set_maya_world(ob, m):
    """Translate / rotate / scale (and shear) for the Maya world matrix ``m`` (Blender axes), pivots kept."""
    x = ensure(ob)
    local = _frame(ob).inverted_safe() @ m
    c = _C()
    lin_m = c.transposed() @ local.to_3x3() @ c
    q, u = _qr(lin_m)
    s = Vector((u[0][0], u[1][1], u[2][2]))
    sh = Matrix(((1.0, u[0][1] / s[1], u[0][2] / s[2]), (0.0, 1.0, u[1][2] / s[2]), (0.0, 0.0, 1.0)))
    ra_m = c.transposed() @ x.Ra @ c
    r_m = q @ ra_m.inverted_safe()
    _set_rotate(ob, x, c @ r_m @ c.transposed())
    from . import axis_display
    sb = axis_display.from_maya(tuple(s), "SCALE")
    ob.scale = [sb[i] / ob.delta_scale[i] for i in range(3)]
    x.t, x.R, x.S = _channels(ob)
    x.Sh = c @ sh @ c.transposed()
    x.t = Vector((0.0, 0.0, 0.0))
    x.t = local.translation - x.matrix().translation
    ob.location = x.t
    sync(ob, x)


def _qr(a):
    """a = q @ u (q orthonormal, u upper triangular); a negative determinant flips every scale (like
    ``Matrix.decompose``)."""
    cols = [Vector(a.col[i]) for i in range(3)]
    qs, u = [], Matrix(((0.0,) * 3,) * 3)
    for j in range(3):
        v = cols[j].copy()
        for i in range(j):
            u[i][j] = qs[i].dot(cols[j])
            v -= u[i][j] * qs[i]
        u[j][j] = v.length
        qs.append(v / v.length if v.length > 1e-12 else Vector([1.0 if k == j else 0.0 for k in range(3)]))
    q = Matrix([[qs[j][i] for j in range(3)] for i in range(3)])
    if q.determinant() < 0:
        q = q * -1.0
        u = u * -1.0
    return q, u


def freeze(ob, frame, w_old, translate=True, rotate=True, scale=True, preserve_normals=True):
    """Maya Freeze Transformations (``makeIdentity -apply``) of a model object whose Blender world matrix was ``w_old``
    and whose frame is now ``frame``. The frozen channels go to identity (rotate with rotateAxis, scale with shear),
    the data takes the change so nothing moves, and the pivots stay on the same points (re-set with preserve from
    zero). Returns the new G (the children's parent inverse)."""
    x = xf(ob)
    m_old = frame.inverted_safe() @ w_old @ _g(ob)          # Maya local matrix in the (new) frame
    # values of the frozen object: identity for the frozen channels, zero pivots
    if translate:
        ob.location = (0.0, 0.0, 0.0)
    if rotate:
        from .operators import freeze as _freeze
        _freeze.clear_rotation(ob)
    if scale:
        ob.scale = ob.delta_scale = (1.0, 1.0, 1.0)
    n = Xf()
    n.t, n.R, n.S = _channels(ob)
    n.Ra = Matrix.Identity(3) if rotate else x.Ra
    n.Sh = Matrix.Identity(3) if scale else x.Sh
    zero = Vector((0.0, 0.0, 0.0))
    n.rp, n.sp, n.rpt, n.spt = zero.copy(), zero.copy(), zero.copy(), zero.copy()
    m0 = n.matrix()
    # old Maya points under the pivots, kept on the same material points
    sp_world = m_old @ x.sp
    rp_world = m_old @ x.rp_point()
    inv0 = m0.inverted_safe()
    eye = Matrix.Identity(3)
    n.sp = inv0 @ sp_world
    n.rp = n.Sh @ n.S @ (inv0 @ rp_world)
    n.spt = (n.Sh @ n.S - eye) @ n.sp
    n.rpt = (n.R @ n.Ra - eye) @ n.rp
    # data: Maya object points x -> m0^-1 m_old x, still in the old G; sync re-expresses it for the new G
    g_old = _g(ob)
    d = g_old @ inv0 @ m_old @ g_old.inverted_safe()
    if ob.type in _BAKE and ob.data is not None:
        from .operators import freeze as _freeze
        _freeze.bake_into_data(ob, d, preserve_normals)
    sync(ob, n)
    return _g(ob)


def reset(ob, translate=True, rotate=True, scale=True):
    """Maya Reset Transformations (``makeIdentity`` without -apply): translate / rotate / scale back to identity and
    every pivot attribute to 0 (rotateAxis with rotate, shear with scale); the data stays in object space."""
    x = ensure(ob)
    zero = Vector((0.0, 0.0, 0.0))
    if translate:
        ob.location = zero
    if rotate:
        from .operators import freeze as _freeze
        _freeze.clear_rotation(ob)
        x.Ra = Matrix.Identity(3)
    if scale:
        ob.scale = (1.0, 1.0, 1.0)
        x.Sh = Matrix.Identity(3)
    if translate and rotate and scale:
        x.rp, x.sp, x.rpt, x.spt = zero.copy(), zero.copy(), zero.copy(), zero.copy()
    x.t, x.R, x.S = _channels(ob)
    sync(ob, x)


def zero(ob):
    """Maya Zero Pivot (``xform -ztp``): every pivot and pivot translate 0, the object stays (translate takes it)."""
    x = ensure(ob)
    m = x.matrix()
    zero_ = Vector((0.0, 0.0, 0.0))
    x.rp, x.sp, x.rpt, x.spt = zero_.copy(), zero_.copy(), zero_.copy(), zero_.copy()
    x.t = zero_.copy()
    x.t = m.translation - x.matrix().translation
    ob.location = x.t
    sync(ob, x)


def center(ob, local_point):
    """Maya Center Pivot (``xform -cp`` / ``-cpc``): both pivots onto the Blender-data point ``local_point`` (the
    bounding-box centre), the way a world pivot move puts them."""
    ensure(ob)
    obj = _g(ob).inverted_safe() @ Vector(local_point)
    world = maya_world(ob) @ obj
    return set_pivots(ob, world, "both", world=True)


def shift(ob, c):
    """The kit's ``freeze.shift_pivot`` on a model object: both pivots onto the Blender-data point ``c`` (world style,
    preserve)."""
    center(ob, c)


def key(ob, attr, index, frame=None, value=None):
    """setKeyframe on pivot attribute ``attr`` component ``index`` (None: all three) at ``frame`` (None: current),
    with ``value`` (Maya axes, BU / degrees) if given."""
    attr = SHORT.get(attr, attr)
    ensure(ob)
    if value is not None and index is not None:
        set_component(ob, attr, index, value)
    if frame is None:
        frame = bpy.context.scene.frame_current
    path = '["%s"]' % prop_name(attr)
    for i in ([index] if index is not None else range(3)):
        ob.keyframe_insert(path, index=i, frame=frame)
    sync(ob, xf(ob), rebake=False)


# --- handlers: objects no constraint can follow --------------------------------------------------------------------

_FOLLOW = _pyset()        # names of model objects whose Blender state is re-synced after their channels change


def _sig_follow(ob):
    """Does ``ob`` need a re-sync when its rotate / scale channels change (no constraint can give its pivot term)?"""
    return bool(ob.get(FOLLOW_PROP) or ORIGIN_PROP in ob.keys() or _driven(ob)
                or any(abs(v) > 1e-12 for v in _read(ob, "rotateAxis"))
                or any(abs(v) > 1e-12 for v in _read(ob, "shear")))


def _needs_follow(ob):
    return _sig_follow(ob) or ob.constraints.get(CON_NAME) is not None


def _note_follow(ob):
    try:
        if _needs_follow(ob):
            _FOLLOW.add(ob.name)
        else:
            _FOLLOW.discard(ob.name)
    except (ReferenceError, AttributeError):
        pass


def follow_names():
    """Names of the objects the handlers re-sync (empty: the handlers write nothing)."""
    return _FOLLOW


def _follow_all():
    from . import update_summary
    for name in list(_FOLLOW):
        ob = bpy.data.objects.get(name)
        if ob is None or G_PROP not in ob.keys():
            _FOLLOW.discard(name)
            continue
        con = ob.constraints.get(CON_NAME)
        moved_space = con is not None and con.owner_space != ('WORLD' if ob.parent is None else 'LOCAL')
        if not moved_space:
            if not _sig_follow(ob):
                continue
            sig = ob.get("allset_pivot_sig")
            if sig is not None and len(sig) == len(_sig(ob)) and all(abs(a - b) < 1e-9
                                                                      for a, b in zip(sig, _sig(ob))):
                continue
        try:
            update_summary.wrote()
            follow(ob)
        except (ReferenceError, RuntimeError, AttributeError):
            pass


@bpy.app.handlers.persistent
def _on_depsgraph(scene, depsgraph=None):
    if _FOLLOW:
        _follow_all()


@bpy.app.handlers.persistent
def _on_frame(scene, depsgraph=None):
    if _FOLLOW:
        _follow_all()


@bpy.app.handlers.persistent
def _on_load(*_args):
    _FOLLOW.clear()
    for ob in bpy.data.objects:
        if G_PROP in ob.keys():
            _note_follow(ob)


def register():
    for h, fn in ((bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                  (bpy.app.handlers.frame_change_post, _on_frame), (bpy.app.handlers.load_post, _on_load)):
        if fn not in h:
            h.append(fn)
    # bpy.data is restricted while the add-on registers: scan the open scene on the first timer tick instead
    bpy.app.timers.register(_on_load_deferred, first_interval=0.0)


def _on_load_deferred():
    try:
        _on_load()
    except (AttributeError, ReferenceError):
        pass
    return None


def unregister():
    for h, fn in ((bpy.app.handlers.depsgraph_update_post, _on_depsgraph),
                  (bpy.app.handlers.frame_change_post, _on_frame), (bpy.app.handlers.load_post, _on_load)):
        if fn in h:
            h.remove(fn)
    if bpy.app.timers.is_registered(_on_load_deferred):
        bpy.app.timers.unregister(_on_load_deferred)


def blender_error(ob):
    """Largest difference between Blender's evaluated world matrix of ``ob`` and Maya's world matrix through G (0 when
    the Blender state reproduces the attributes); for tests and the parity harness."""
    want = _frame(ob) @ maya_local(ob) @ _g(ob).inverted_safe()
    got = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world
    return max(abs(want[i][j] - got[i][j]) for i in range(4) for j in range(4))
