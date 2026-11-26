# SPDX-License-Identifier: GPL-3.0-or-later
"""A ``maya.cmds`` look-alike for the command line.

Re-implemented from Maya's documented command behaviour (flag long/short
names, return values and Maya's results) — no Maya code. Numbers are in the
scene's display units like Maya's current linear unit (cm by default) and angles in degrees (radians if
the scene's rotation unit is radians). Attribute names match the Channel Box (``ui/cb_keys.py`` MAIN). Axes follow the
Channel Box: with the Y-up display (``axis_display``) every number read or typed is in Maya's axes (translateY =
Blender Z, translateZ = -Blender Y, matrices conjugated by ``YUP``); with Z-up they are Blender's as they are.

Supported: ls, select, move, rotate, scale, setAttr, getAttr, addAttr, xform, polyCube, polySphere, polyCylinder,
polyPlane, polyCone, polyTorus, delete, rename, objExists, listRelatives, parent, group, duplicate, spaceLocator (``cmds_dag.py``),
currentTime, setKeyframe, cutKey, keyframe, playbackOptions (``cmds_anim.py``), file (``cmds_file.py``), polyBevel3,
polyBevel, polySmooth, polyUnite, polyAutoProjection, polyPlanarProjection (``cmds_poly_ops.py``); camera / locator
shape attributes in getAttr / setAttr (``cmds_shape_attrs.py``).
Anything else raises AttributeError.
"""

import fnmatch
import functools
import math
import re

import bpy
from mathutils import Euler, Matrix, Vector

from .. import axis_display as _axes
from ..operators import units as _units

__all__ = ["ls", "select", "move", "rotate", "scale", "setAttr", "getAttr", "addAttr", "xform",
           "polyCube", "polySphere", "polyCylinder", "polyPlane", "delete", "rename",
           "objExists", "listRelatives", "currentTime",
           "parent", "group", "duplicate", "spaceLocator",
           "setKeyframe", "cutKey", "keyframe", "playbackOptions", "file",
           # cmds_rig.py, cmds_misc.py
           "makeIdentity", "parentConstraint", "pointConstraint", "orientConstraint", "scaleConstraint",
           "aimConstraint", "joint", "connectAttr", "disconnectAttr", "isConnected", "listConnections",
           "connectionInfo", "nodeType", "objectType", "attributeQuery", "currentUnit", "sets", "shadingNode",
           "polyExtrudeFacet", "polyEvaluate", "exactWorldBoundingBox", "listHistory", "camera",
           # creation (below), cmds_poly_ops.py, cmds_dag_ops.py
           "polyCone", "polyTorus", "polyPrism", "polyPyramid", "polyPipe", "polyHelix", "polyPlatonic", "polyBevel3",
           "polyBevel", "polySmooth", "polyUnite", "polyAutoProjection",
           "polyPlanarProjection", "polyTriangulate", "polyReduce",
           # cmds_dag_ops.py
           "ungroup", "instance", "matchTransform", "polyCBoolOp"]


def __getattr__(name):
    if name.startswith("__"):
        raise AttributeError(name)
    raise AttributeError(f"maya.cmds.{name} is not available in Maya Workflow Kit (cmds_shim)")


# --- units, flags, objects ----------------------------------------------------------

def linear_factor(scene=None):
    """Blender units per Maya linear unit (= one scene display unit)."""
    return _units.maya_unit(scene)


def _to_bu(v):
    return v * linear_factor()


def _from_bu(v):
    return v / linear_factor()


def _degrees():
    return bpy.context.scene.unit_settings.system_rotation != 'RADIANS'


def _to_rad(v):
    return math.radians(v) if _degrees() else v


def _from_rad(v):
    return math.degrees(v) if _degrees() else v


# --- Y-up display (axis_display): Maya axes in, Blender axes stored ----------------------------------------------

YUP = Matrix.Rotation(math.pi / 2, 4, 'X')     # change of basis: blender = YUP @ maya
YUP_INV = YUP.inverted()


def to_maya(v, kind="LOC"):
    """Blender (x, y, z) -> the Maya-axis numbers a command shows (as is with Z-up)."""
    return list(_axes.to_maya(tuple(v), kind))


def from_maya(v, kind="LOC"):
    """Maya-axis numbers a command was given -> Blender (x, y, z) (as is with Z-up)."""
    return Vector(_axes.from_maya(tuple(v), kind))


def matrix_to_maya(m):
    """A Blender matrix as Maya's (C^-1 M C with the Y-up display)."""
    return YUP_INV @ m @ YUP if _axes.on() else m.copy()


def matrix_from_maya(m):
    return YUP @ m @ YUP_INV if _axes.on() else m.copy()


def new_rotation_mode(ob):
    """A node a command makes rotates in Maya's default order xyz (Y-up display: Blender 'XZY')."""
    mode = _axes.default_rotation_mode()
    if _axes.on() and getattr(ob, "rotation_mode", None) in ROTATE_ORDERS and ob.rotation_mode != mode:
        rot = ob.rotation_euler.to_matrix()
        ob.rotation_mode = mode
        ob.rotation_euler = rot.to_euler(mode)     # the same rotation (a level camera's rx 90 stays rx 90)


class _Flags:
    """Maya flags have a long and a short name; unknown flags are an error."""

    def __init__(self, cmd, kwargs):
        self.cmd = cmd
        self.kw = dict(kwargs)

    def get(self, long, short=None, default=None):
        for key in (long, short):
            if key and key in self.kw:
                return self.kw.pop(key)
        return default

    def done(self):
        if self.kw:
            raise TypeError(f"{self.cmd}: Invalid flag '{next(iter(self.kw))}'")


def _flatten(args):
    for a in args:
        if isinstance(a, (list, tuple)):
            yield from _flatten(a)
        else:
            yield a


# Maya locators: a kit Empty marked by ``create.LOCATOR_PROP`` (Create > Locator, spaceLocator); its shape name
# follows the transform like Maya's rename (Maya: box10 -> boxShape10, hero -> heroShape)
_TRAIL = re.compile(r"^(.*?)(\d+)$")


def shape_name_for(name):
    m = _TRAIL.match(name)
    return f"{m.group(1)}Shape{m.group(2)}" if m and m.group(1) else f"{name}Shape"


def is_locator(ob):
    from ..operators import create
    return ob.type == 'EMPTY' and bool(ob.get(create.LOCATOR_PROP))


def is_image_plane(ob):
    """An image empty: a Maya image plane (Create > Free Image Plane, the panel's Image Plane button)."""
    return getattr(ob, "type", None) == 'EMPTY' and ob.empty_display_type == 'IMAGE'


def shape_of(ob):
    """Maya shape name under ``ob`` (its data, or a locator's), None for a plain transform. ``allset_shape_name``
    (an ID prop) names a shape Blender can't (a wire's base copy shares its curve's shape name; a positionMarker)."""
    own = ob.get("allset_shape_name") if hasattr(ob, "get") else None
    if isinstance(own, str) and own:
        return own
    if hasattr(ob, "get") and ob.get("allset_no_shape"):
        return None                       # a MASH Instancer: Maya's instancer is a transform without a shape
    if is_image_plane(ob):
        return shape_name_for(ob.name)    # imagePlane1 -> imagePlaneShape1 (the empty's data is its image)
    if ob.data is not None:
        return ob.data.name
    if _empty_shape(ob):
        return f"{ob.name}Shape"          # a cluster / softMod handle's shape (operators/cluster_soft_mod.py)
    if not is_locator(ob):
        return None
    from ..operators import create
    return f"{ob.name}Shape" if ob.get(create.LOCATOR_PROP) == PLAIN_SHAPE else shape_name_for(ob.name)


PLAIN_SHAPE = 2       # a locator whose shape is "<name>Shape" (after a rename from a name without digits)


def renamed_shape(old_name, old_shape, new_name):
    """Maya's shape name after renaming its transform ``old_name`` -> ``new_name`` (Maya's rule): a
    shape named like the old transform's ``<base>Shape<N>`` follows as ``shape_name_for(new)`` (pCube1 -> box10:
    boxShape10, -> hero: heroShape); any other shape becomes ``<new>Shape`` (ctrl / ctrlShape -> ctrl2: ctrl2Shape)."""
    return shape_name_for(new_name) if old_shape == shape_name_for(old_name) and _TRAIL.match(old_name)         else f"{new_name}Shape"


_LIGHT_TYPES = {'POINT': "pointLight", 'SUN': "directionalLight", 'SPOT': "spotLight", 'AREA': "areaLight"}
_OBJECT_SHAPE = {'MESH': "mesh", 'CAMERA': "camera", 'CURVE': "nurbsCurve", 'SURFACE': "nurbsSurface",
                 'LATTICE': "lattice", 'CURVES': "xgmSplineDescription"}   # hair Curves: an interactive groom


def _empty_shape(ob):
    """The Maya shape type an empty stands for besides a locator ('clusterHandle', 'softModHandle'), else None."""
    try:
        # a Point Cloud stands for a Maya particle / nParticle shape (cmds_dyn_ops.py)
        t = ob.get("allset_shape_type") if ob.data is None or ob.type == 'POINTCLOUD' else None
    except (AttributeError, TypeError):
        return None
    return t if isinstance(t, str) and t else None


def shape_type(ob):
    """Maya node type of ``ob``'s shape ("mesh", "locator", "pointLight", ...), None without one."""
    if _empty_shape(ob):
        return _empty_shape(ob)
    if is_locator(ob):
        return "locator"
    if is_image_plane(ob):
        return "imagePlane"
    if ob.type == 'LIGHT' and ob.data is not None:
        return ob.get("allset_maya_light") or _LIGHT_TYPES.get(ob.data.type, "light")   # ambientLight (cmds_edit_ops)
    return _OBJECT_SHAPE.get(ob.type) if ob.data is not None else None


def type_matches(maya_type, kind, ob):
    """Does a DAG item ('T' transform / 'S' shape of ``ob``) count as ``maya_type`` (``ls -type`` / ``listRelatives
    -type``)?"""
    if kind == 'T':
        return maya_type in ("transform", "dagNode") or (maya_type == "joint" and ob.type == 'ARMATURE') or \
            maya_type == ob.get("allset_node_type")       # ikHandle / ikEffector empties (operators/ik_handle.py)
    st = shape_type(ob)
    return st is not None and (maya_type in (st, "shape", "dagNode") or
                               (maya_type == "light" and st.endswith("Light")) or
                               (maya_type == "camera" and st == "stereoRigCamera"))   # stereo_camera_rig.py


def _object(name):
    if isinstance(name, bpy.types.Object):
        return name
    short = str(name).rsplit("|", 1)[-1].rsplit("->", 1)[-1]    # an underworld node: curveShape1->positionMarker1
    if "." in short or "[" in short:
        raise RuntimeError(f"Components are not supported: {name}")
    ob = bpy.data.objects.get(short)
    if ob is None:  # a shape name ("pCubeShape1", "locatorShape1") -> its transform
        ob = next((o for o in bpy.data.objects if shape_of(o) == short), None)
    if ob is None:
        raise ValueError(f"No object matches name: {name}")
    return ob


def _is_shape_name(name):
    short = str(name).rsplit("|", 1)[-1]
    return bpy.data.objects.get(short) is None and any(shape_of(o) == short for o in bpy.data.objects)


def _objects(args, default_selection=True):
    names = list(_flatten(args))
    if names:
        return [_object(n) for n in names]
    if default_selection:
        sel = _selection()
        if not sel:
            raise RuntimeError("Nothing selected")
        return sel
    return []


def _view_layer():
    vl = bpy.context.view_layer
    vl.update()  # objects added/removed by earlier commands
    return vl


def _selection():
    """Selected objects in Maya order: the active (lead) object last."""
    vl = _view_layer()
    sel = [o for o in vl.objects if o is not None and o.select_get()]
    active = vl.objects.active
    if active in sel:
        sel.remove(active)
        sel.append(active)
    return sel


def _select_only(obs):
    """Maya commands that make nodes select them (Maya: polyCube, group, duplicate, parent, spaceLocator)."""
    vl = _view_layer()
    for o in vl.objects:
        if o is not None and o.select_get():
            o.select_set(False)
    for o in obs:
        try:
            o.select_set(True)
        except RuntimeError:     # not in this view layer
            continue
        vl.objects.active = o


# Maya's startup cameras: the kit draws them as Outliner rows, Maya's names are taken (Maya: group -n top
# -> top1)
DEFAULT_CAMERAS = ("persp", "top", "front", "side")


def unique_name(name, exclude=None):
    """``name`` if no other object has it, else Maya's increment (Maya: rename to a taken "hero" -> hero1,
    polyCube -n pCube1 with pCube1 taken -> pCube2)."""
    from ..operators import naming
    taken = {o.name for o in bpy.data.objects if o is not exclude} | set(DEFAULT_CAMERAS)
    if name not in taken:
        return name
    base = naming.base_name(name)
    return f"{base}{naming.next_number(base, taken)}"


def set_name(ob, name, shape=True):
    """Rename ``ob`` the Maya way: unique, and a single-user shape follows (``renamed_shape``)."""
    old, old_shape = ob.name, shape_of(ob)
    ob.name = unique_name(str(name), exclude=ob)
    if shape and old_shape is not None:
        new_shape = renamed_shape(old, old_shape, ob.name)
        if ob.data is not None and ob.data.users == 1 and not is_image_plane(ob):    # not an image plane's image
            ob.data.name = new_shape
        elif is_locator(ob):
            from ..operators import create
            ob[create.LOCATOR_PROP] = PLAIN_SHAPE if new_shape == f"{ob.name}Shape" and                 new_shape != shape_name_for(ob.name) else True
    return ob.name


# --- ls / select ------------------------------------------------------------------

def _match(pattern):
    """Objects named by ``pattern`` (``*`` / ``?`` wildcards on transform or shape names) as (kind, ob) items."""
    if any(c in str(pattern) for c in "*?") and "." not in str(pattern):
        out = []
        for o in bpy.context.scene.objects:
            if fnmatch.fnmatchcase(o.name, pattern):
                out.append(('T', o))
            sh = shape_of(o)
            if sh is not None and fnmatch.fnmatchcase(sh, pattern):
                out.append(('S', o))
        return out
    return [('S' if _is_shape_name(pattern) else 'T', _object(pattern))]


# kit helper objects that are no Maya node: an RP handle's pole target, a 3+ bone RP chain's bone helpers
# (operators/ik_rp.py)
INTERNAL_KEYS = ("allset_pole_of", "allset_rp_rot_of", "allset_pin",   # allset_pin: a uvPin / proximityPin helper
                 "allset_dyn_helper")       # a rigid-body interpenetration pair (cmds_dyn_ops.py)


def internal(ob):
    """Is ``ob`` a kit helper object that Maya has no node for (``ls`` leaves it out)?"""
    try:
        return any(k in ob for k in INTERNAL_KEYS)
    except (TypeError, ReferenceError):
        return False


def ls(*args, **kwargs):
    f = _Flags("ls", kwargs)
    sl = f.get("selection", "sl", False)
    typ = f.get("type", "typ")
    long = f.get("long", "l", False)
    transforms = f.get("transforms", "tr", False)
    shapes = f.get("shapes", "s", False)
    f.get("dag", None, False)
    f.done()
    if args:
        items = [it for n in _flatten(args) for it in _match(n)]
    elif sl:
        items = [('T', o) for o in _selection()]
    else:
        items = [it for o in bpy.context.scene.objects if not internal(o)
                 for it in ([('T', o)] + ([('S', o)] if shape_of(o) else []))]
    if transforms:
        typ = "transform"
    if shapes:
        typ = "shape"
    if typ is not None:     # Maya filters what is named; ``ls -sl -type mesh`` with a transform selected is empty
        types = typ if isinstance(typ, (list, tuple)) else [typ]
        items = [(k, o) for k, o in items if any(type_matches(t, k, o) for t in types)]
    out = []
    for k, o in items:
        name = _item_name(k, o, long)
        if name not in out:
            out.append(name)
    if typ is not None and not args and not sl:
        # Maya's startup cameras (persp / top / front / side, no Blender object) are transforms and cameras too;
        # Maya lists them in name order with the scene's
        types = typ if isinstance(typ, (list, tuple)) else [typ]
        cams = [("|" if long else "") + c for c in DEFAULT_CAMERAS if bpy.data.objects.get(c) is None]
        extra = [c for c in cams if "transform" in types] + [c + "Shape" for c in cams if "camera" in types]
        if extra:
            out = sorted(out + [c for c in extra if c not in out])
    return out


def _item_name(kind, ob, long=False):
    if kind == 'S':
        return f"{_long_name(ob)}|{shape_of(ob)}" if long else shape_of(ob)
    return _long_name(ob) if long else ob.name


def _long_name(ob):
    parts = []
    while ob is not None:
        parts.append(ob.name)
        ob = ob.parent
    return "|" + "|".join(reversed(parts))


def select(*args, **kwargs):
    f = _Flags("select", kwargs)
    clear = f.get("clear", "cl", False)
    add = f.get("add", None, False) or f.get("addFirst", "af", False)
    deselect = f.get("deselect", "d", False)
    toggle = f.get("toggle", "tgl", False)
    f.get("replace", "r", False)
    f.done()
    vl = _view_layer()
    obs = [o for n in _flatten(args) for _k, o in _match(n)]
    if clear or not obs:  # select with nothing given clears the selection
        for o in vl.objects:
            if o is not None:
                o.select_set(False)
        return None
    if not (add or deselect or toggle):
        for o in vl.objects:
            if o is not None:
                o.select_set(False)
    for o in obs:
        state = not o.select_get() if toggle else not deselect
        o.select_set(state)
        if state:
            vl.objects.active = o
    return None


# --- transforms --------------------------------------------------------------------

def _split_values(args, count=3):
    values, rest = [], []
    for a in _flatten(args):
        if isinstance(a, (int, float)) and not isinstance(a, bool) and len(values) < count and not rest:
            values.append(float(a))
        else:
            rest.append(a)
    if len(values) != count:
        raise ValueError(f"Expected {count} values, got {len(values)}")
    return values, rest


def move(*args, **kwargs):
    f = _Flags("move", kwargs)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", True)
    f.get("worldSpace", "ws", True)
    os_ = f.get("objectSpace", "os", False)
    f.get("worldSpaceDistance", "wsd", False)     # along the object's axes in world units (the kit ignores scale)
    f.done()
    values, names = _split_values(args)
    v = from_maya([_to_bu(x) for x in values])
    for ob in _objects(names):
        if os_ and relative:      # along the object's own axes (its rotate), in its parent's units
            ob.location = ob.location + ob.rotation_euler.to_matrix() @ v
            continue
        # Maya ``move -a`` sets the world translate (the pivot keeps its offset from it: parity scenario 08, a group
        # with a centred pivot moved to 0 0 2 reads translate 0 0 2); the kit's world translate leaves out the
        # pivot offset (``maya_world``)
        # with a turned pivot (rotate about a pivot off the origin) Maya puts the translate values, not the world
        # matrix's translation, at the point (parity 301: a group rotated about its centred pivot, moved to 2 0 0,
        # reads translate 2 0 0)
        bpy.context.view_layer.update()
        mw = maya_world(ob)
        mw.translation = mw.translation + (v if relative else v - _frame(ob) @ Vector(ob.location))
        set_maya_world(ob, mw)
    return None


def _about_pivot(ob, pivot, change):
    """Run ``change()`` (a rotate / scale of ``ob``'s channels) about the world point ``pivot`` (Maya ``-p``, Maya
    units / axes) instead of the object's own pivot: the turn's offset goes into the pivot offset (Maya: the
    pivot translate), translate stays. ``pivot`` None: about the object's pivot."""
    if pivot is None:
        change()
        return
    p = from_maya([_to_bu(float(x)) for x in pivot])
    bpy.context.view_layer.update()
    rp = pivot_vector(ob)
    old = ob.matrix_world.copy()
    change()
    bpy.context.view_layer.update()
    turn = ob.matrix_world.to_3x3() @ old.to_3x3().inverted_safe()
    o = old.translation
    shift = (p + turn @ (o - p)) - o
    ob.delta_location = Vector(ob.delta_location) + _frame(ob).to_3x3().inverted_safe() @ shift
    ob[PIVOT_PROP] = [*rp, *ob.delta_location]
    bpy.context.view_layer.update()


def rotate(*args, **kwargs):
    """``rotate x y z [objects]``: absolute (the rotate values) or ``-r`` relative: added to the rotate values, or
    about the object's own axes (``-os``) / the world's (``-ws``); ``-p`` turns about a world point."""
    f = _Flags("rotate", kwargs)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", True)
    os_ = f.get("objectSpace", "os", None)
    ws = f.get("worldSpace", "ws", False)
    pivot = f.get("pivot", "p")
    f.done()
    # -r without a space flag adds to the rotate values (parity 07: zxy, ry 20 + 15 = 35); -os turns about the
    # object's own axes, -ws about the world's
    space = "os" if os_ else "ws" if ws else None
    values, names = _split_values(args)
    rad = from_maya([_to_rad(x) for x in values], "ROT")
    for ob in _objects(names):
        def change(ob=ob):
            if not relative or space is None:
                for i in range(3):
                    ob.rotation_euler[i] = ob.rotation_euler[i] + rad[i] if relative else rad[i]
                return
            mode = ob.rotation_mode if ob.rotation_mode in ROTATE_ORDERS else 'XYZ'
            turn = Euler(rad, mode).to_matrix()
            cur = ob.rotation_euler.to_matrix()
            if space == "ws":
                bpy.context.view_layer.update()
                par = _frame(ob).to_3x3().normalized()
                new = par.inverted_safe() @ turn @ par @ cur
            else:
                new = cur @ turn
            ob.rotation_euler = new.to_euler(mode, ob.rotation_euler)
        _about_pivot(ob, pivot, lambda ob=ob, change=change: _with_shown_euler(ob, change))
    return None


def scale(*args, **kwargs):
    """``scale x y z [objects]``: absolute or ``-r`` relative (multiplies); ``-p`` scales about a world point."""
    f = _Flags("scale", kwargs)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", True)
    f.get("objectSpace", "os", False)
    f.get("worldSpace", "ws", False)
    pivot = f.get("pivot", "p")
    f.done()
    values, names = _split_values(args)
    values = from_maya(values, "SCALE")
    for ob in _objects(names):
        def change(ob=ob):
            for i in range(3):
                ob.scale[i] = ob.scale[i] * values[i] if relative else values[i]
        _about_pivot(ob, pivot, change)
    return None


# --- Maya matrices (no pivot offset: the kit's delta_location is Maya's pivot) ---------------------------

def _frame(ob):
    """Matrix taking ``ob.matrix_basis`` to world (parent, parent inverse, bone / vertex parents); an object with
    separate pivots (``maya_pivots``): its parent frame (its Pivot constraint isn't in ``matrix_basis``)."""
    from .. import maya_pivots
    if maya_pivots.has_model(ob):
        return maya_pivots._frame(ob)
    return _frame_blender(ob)


def _frame_blender(ob):
    return ob.matrix_world @ ob.matrix_basis.inverted_safe()


# Maya's rotate pivot in object space, as a command set it: [x, y, z (BU, Blender axes), then the delta_location it
# went with]. The kit keeps only the pivot's offset in the parent's frame (delta_location = Maya's rotatePivot +
# rotatePivotTranslate); without this record the pivot is taken as set at the current rotate / scale (the
# rotatePivotTranslate absorbs any turn), with it a later rotate turns about the pivot like Maya's.
PIVOT_PROP = "allset_cmds_pivot"


def note_pivot(ob):
    """Record ``ob``'s current pivot as Maya's object-space rotatePivot (a command just set it)."""
    dl = Vector(ob.delta_location)
    if dl.length < 1e-9:
        if PIVOT_PROP in ob:
            del ob[PIVOT_PROP]
        return
    c = ob.matrix_basis.to_3x3().inverted_safe() @ dl
    ob[PIVOT_PROP] = [*c, *dl]


def pivot_vector(ob):
    """Maya's rotatePivot of ``ob`` in object space (BU, Blender axes)."""
    from .. import maya_pivots
    if maya_pivots.has_model(ob):
        return maya_pivots._to_b(maya_pivots.get(ob, "rotatePivot"))
    rec = ob.get(PIVOT_PROP)
    dl = Vector(ob.delta_location)
    if rec is not None and len(rec) == 6 and (Vector(rec[3:]) - dl).length < 1e-7:
        return Vector(rec[:3])
    return ob.matrix_basis.to_3x3().inverted_safe() @ dl


def maya_local(ob):
    """Maya's local matrix of ``ob`` (translate / rotate / scale and the pivot's turn; the object's own origin is
    the pivot, ``pivot_vector``); with separate pivots (``maya_pivots``) the full Maya matrix."""
    from .. import maya_pivots
    if maya_pivots.has_model(ob):
        return maya_pivots.xf(ob).matrix()
    m = ob.matrix_basis @ Matrix.Translation(-pivot_vector(ob))
    off = _axes.rest_offset(ob)          # a level camera / light: Blender's rest turn is Maya's rotate 0
    return m @ Matrix.Rotation(-off, 4, 'X') if off else m


def _shown_euler(ob):
    """``ob``'s rotate values in Blender axes without a camera's / light's rest turn (``axis_display.rest_offset``)."""
    off = _axes.rest_offset(ob)
    if not off or ob.rotation_mode not in ROTATE_ORDERS:
        return list(ob.rotation_euler)
    return _axes.shown_rotation(ob.rotation_euler, ob.rotation_mode, off)


def _with_shown_euler(ob, change):
    """Run ``change()`` on the rotate values without the rest turn, then put the turn back."""
    off = _axes.rest_offset(ob)
    if not off or ob.rotation_mode not in ROTATE_ORDERS:
        change()
        return
    ob.rotation_euler = _shown_euler(ob)
    try:
        change()
    finally:
        ob.rotation_euler = _axes.stored_rotation(ob.rotation_euler, ob.rotation_mode, off, ob.rotation_euler)


def maya_world(ob):
    from .. import maya_pivots
    if maya_pivots.has_model(ob):            # separate pivots: Blender's world matrix through G
        return maya_pivots.maya_world(ob)
    return _frame(ob) @ maya_local(ob)


def set_maya_world(ob, m):
    """Give ``ob`` the Maya world matrix ``m`` (BU). A local matrix with shear (rotated child of a non-uniformly
    scaled parent) keeps the residual in the parent inverse like ``parenting.set_parent_maya``. Separate pivots
    (``maya_pivots``): Maya's decomposition with the pivots kept."""
    from .. import maya_pivots
    if maya_pivots.has_model(ob):
        maya_pivots.set_maya_world(ob, m)
        return
    off = _axes.rest_offset(ob)
    if off:
        m = m @ Matrix.Rotation(off, 4, 'X')
    dl = Vector(ob.delta_location)
    rec = ob.get(PIVOT_PROP)
    pv = pivot_vector(ob) if rec is not None and (Vector(rec[3:]) - dl).length < 1e-7 else None

    def with_pivot(local):
        # the recorded pivot turns with the object (Maya: rotatePivot fixed, the world pivot follows)
        return local @ Matrix.Translation(pv) if pv is not None else Matrix.Translation(dl) @ local
    if ob.parent is not None and ob.parent_type == 'OBJECT':
        # the parent's Maya frame (freeze.frame_inverse: its G with separate pivots, a plain group's pivot offset
        # taken out), as parenting.set_parent_maya gives it
        from ..operators.freeze import frame_inverse
        pg = frame_inverse(ob.parent)
        local = (ob.parent.matrix_world @ pg).inverted_safe() @ m
        t, q, s = local.decompose()
        trs = Matrix.LocRotScale(t, q, s)
        residual = local @ trs.inverted_safe()
        exact = all(abs(residual[i][j] - (1.0 if i == j else 0.0)) < 1e-6 for i in range(4) for j in range(4))
        ob.matrix_parent_inverse = pg if exact else pg @ residual
        ob.matrix_basis = with_pivot(trs)
    else:
        ob.matrix_basis = with_pivot(_frame(ob).inverted_safe() @ m)


def _flat_matrix(m):
    """The 16 numbers of a Maya matrix: row-major with the translation in the last row (= Blender's columns), lengths in Maya
    units, Maya's axes (``matrix_to_maya``)."""
    k = linear_factor()
    m = matrix_to_maya(m)
    return [m[i][j] / k if (i < 3 and j == 3) else m[i][j] for j in range(4) for i in range(4)]


def _matrix_from_maya(values):
    v = [float(x) for x in _flatten(values)]
    if len(v) != 16:
        raise ValueError(f"Expected 16 matrix values, got {len(v)}")
    k = linear_factor()
    m = Matrix([[v[j * 4 + i] for j in range(4)] for i in range(4)])
    for i in range(3):
        m[i][3] *= k
    return matrix_from_maya(m)


def _euler_deg(ob, m):
    """Maya rotate values (degrees) of the Blender matrix ``m`` in ``ob``'s rotate order (Maya's solution: the middle
    angle within +-90 degrees, where Blender's ``to_euler`` picks the smaller angle sum)."""
    order = ob.rotation_mode if ob.rotation_mode in ROTATE_ORDERS else _axes.default_rotation_mode()
    e = m.to_3x3().normalized().to_euler(order)
    mid = "XYZ".index(order[1])
    if abs(e[mid]) > math.pi / 2 + 1e-6:
        for i in range(3):
            v = math.pi - e[i] if i == mid else e[i] - math.pi if e[i] >= 0 else e[i] + math.pi
            e[i] = v - 2 * math.pi if v > math.pi else v + 2 * math.pi if v <= -math.pi else v
    return [_from_rad(a) for a in to_maya(e, "ROT")]


def _corners(ob):
    if ob.type == 'EMPTY':
        r = ob.empty_display_size
        return [ob.matrix_world @ Vector((x, y, z)) for x in (-r, r) for y in (-r, r) for z in (-r, r)]
    if ob.type in {'MESH', 'CURVE', 'SURFACE', 'LATTICE', 'FONT', 'META', 'ARMATURE'}:
        return [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    return [ob.matrix_world.translation.copy()]


def bounding_box(ob):
    """World bounding box of ``ob`` and everything under it, Maya units (xmin ymin zmin xmax ymax zmax)."""
    pts = [to_maya(p) for o in [ob, *ob.children_recursive] for p in _corners(o)]
    k = linear_factor()
    return [min(p[i] for p in pts) / k for i in range(3)] + [max(p[i] for p in pts) / k for i in range(3)]


def pivot_object_space(ob):
    """Maya rotate pivot in object space (``pivot_vector``), Maya units and axes."""
    return [_from_bu(x) for x in to_maya(pivot_vector(ob))]


def xform(*args, **kwargs):
    f = _Flags("xform", kwargs)
    query = f.get("query", "q", False)
    t = f.get("translation", "t")
    ro = f.get("rotation", "ro")
    s = f.get("scale", "s")
    m = f.get("matrix", "m")
    bb = f.get("boundingBox", "bb")
    rp = f.get("rotatePivot", "rp")
    sp = f.get("scalePivot", "sp")
    piv = f.get("pivots", "piv")
    cp = f.get("centerPivots", "cp", False)
    sh = f.get("shear", "sh")
    ws = f.get("worldSpace", "ws", False)
    f.get("objectSpace", "os", False)
    relative = f.get("relative", "r", False)
    f.get("absolute", "a", False)
    f.get("preserve", "p", False)
    f.get("euler", "eu", False)
    f.done()
    obs = _objects(args)
    if query:
        ob = obs[0]
        bpy.context.view_layer.update()          # matrix_world after earlier channel edits
        if m:
            return _flat_matrix(maya_world(ob) if ws else maya_local(ob))
        if bb:
            return bounding_box(ob)
        if rp or sp:
            return [_from_bu(x) for x in to_maya(ob.matrix_world.translation)] if ws else pivot_object_space(ob)
        if piv:
            p = [_from_bu(x) for x in to_maya(ob.matrix_world.translation)] if ws else pivot_object_space(ob)
            return p + p   # the kit has one pivot for rotate and scale
        if t:
            loc = maya_world(ob).translation if ws else ob.location
            return [_from_bu(x) for x in to_maya(loc)]
        if ro:
            return _euler_deg(ob, maya_world(ob)) if ws else [_from_rad(x) for x in to_maya(_shown_euler(ob), "ROT")]
        if s:
            return to_maya(maya_world(ob).to_scale() if ws else ob.scale, "SCALE")
        if sh:
            return [0.0, 0.0, 0.0]
        raise TypeError("xform -query needs -translation, -rotation, -scale, -matrix, -boundingBox or a pivot flag")
    from ..operators import freeze, pivot
    bpy.context.view_layer.update()          # matrix_world after earlier channel edits (scale, then -piv)
    for ob in obs:
        if piv is not None:
            p = from_maya([_to_bu(x) for x in piv])
            pivot.match_pivot(ob, p if ws else maya_world(ob) @ p)
            note_pivot(ob)
        if cp:
            freeze.center_pivot(bpy.context, [ob])
            note_pivot(ob)
        if m is not None:
            mat = _matrix_from_maya(m)
            if ws:
                set_maya_world(ob, mat)
            else:
                ob.matrix_basis = Matrix.Translation(Vector(ob.delta_location)) @ mat
        if t is not None:
            v = from_maya([_to_bu(x) for x in t])
            if ws:
                bpy.context.view_layer.update()
                mw = maya_world(ob)
                mw.translation = mw.translation + v if relative else v
                set_maya_world(ob, mw)
            else:
                ob.location = ob.location + v if relative else v
        if ro is not None:
            rad = from_maya([_to_rad(x) for x in ro], "ROT")

            def change(ob=ob, rad=rad):
                for i in range(3):
                    ob.rotation_euler[i] = ob.rotation_euler[i] + rad[i] if relative else rad[i]
            _with_shown_euler(ob, change)
        if s is not None:
            sc = from_maya(s, "SCALE")
            for i in range(3):
                ob.scale[i] = ob.scale[i] * sc[i] if relative else sc[i]
        bpy.context.view_layer.update()
    return None


# --- attributes ---------------------------------------------------------------------------

# Maya attribute -> (Channel Box key or compound keys).
_COMPOUND = {"translate": ("tx", "ty", "tz"), "t": ("tx", "ty", "tz"),
             "rotate": ("rx", "ry", "rz"), "r": ("rx", "ry", "rz"),
             "scale": ("sx", "sy", "sz"), "s": ("sx", "sy", "sz")}
_SCALAR = {"translateX": "tx", "translateY": "ty", "translateZ": "tz",
           "rotateX": "rx", "rotateY": "ry", "rotateZ": "rz",
           "scaleX": "sx", "scaleY": "sy", "scaleZ": "sz", "visibility": "v",
           **{k: k for k in ("tx", "ty", "tz", "rx", "ry", "rz", "sx", "sy", "sz", "v")}}
# Maya rotateOrder enum (xyz yzx zxy xzy yxz zyx) = Blender's Euler modes of the same names (Z-up display; with the
# Y-up display the Blender mode is the Maya order with Y and Z swapped: ``axis_display.ORDER_M2B``)
ROTATE_ORDERS = ('XYZ', 'YZX', 'ZXY', 'XZY', 'YXZ', 'ZYX')
MAYA_ORDERS = ("xyz", "yzx", "zxy", "xzy", "yxz", "zyx")


def rotate_order_index(ob):
    """Maya rotateOrder enum value of ``ob`` (0 = xyz for quaternion / axis-angle)."""
    maya = _axes.maya_order(ob.rotation_mode)
    return MAYA_ORDERS.index(maya) if maya in MAYA_ORDERS else 0


def rotation_mode_of(index):
    """Blender rotation mode for Maya rotateOrder enum value ``index``."""
    return _axes.blender_order(MAYA_ORDERS[int(index)])


def _split_attr(attr):
    if "." not in str(attr):
        raise ValueError(f"Expected node.attribute, got {attr!r}")
    node, name = str(attr).split(".", 1)
    return _object(node), name


def _cb():
    from ..ui import channel_box
    return channel_box


def _sign(key, ob=None):
    from ..ui.cb_keys import channel_sign
    return channel_sign(key, ob)


def channel_keys(ob, name):
    """Channel Box keys behind Maya attribute ``name`` of ``ob`` (custom attributes as ``cp:<name>``), or None."""
    if name in _COMPOUND:
        return _COMPOUND[name]
    if name in _SCALAR:
        return (_SCALAR[name],)
    if name in ob.keys() and not name.startswith("_"):
        return (_cb().CUSTOM_PREFIX + name,)
    if name in ("intensity", "in") and ob.type == 'LIGHT':
        return (_cb().SHAPE_PREFIX + "energy",)      # a light's intensity = Blender's Power (a sun: Strength) as is
    return None


def to_internal(key, value, ob=None):
    """Maya value of channel ``key`` -> the value Blender stores (property / F-curve; Y-up display: with the sign
    of ``channel_sign``, ``ob`` the node or None for an object)."""
    kind = _cb().channel_path(key, ob)[2]
    sign = _sign(key, ob)
    if kind == "LOC":
        return _to_bu(value) * sign
    if kind == "ROT":
        return _to_rad(value) * sign
    if kind == "VIS":
        return 0.0 if value else 1.0          # hide_viewport
    return value


def from_internal(key, value, ob=None):
    kind = _cb().channel_path(key, ob)[2]
    sign = _sign(key, ob)
    if kind == "LOC":
        return _from_bu(value) * sign
    if kind == "ROT":
        return _from_rad(value) * sign
    if kind == "VIS":
        return value < 0.5
    return value


def _get_key(ob, key, time=None):
    if time is not None and isinstance(ob, bpy.types.Object):
        from ..operators import anim_layers as _al
        if _al.has_layers(ob):           # a layered channel: the layers' result, not the shown layer's curve
            try:
                path, idx, kind = _cb().channel_path(key, ob)
                v = _al.result(ob, path, max(idx, 0), float(time)) if kind not in ("VIS", "CUSTOM") else None
            except Exception:
                v = None
            if v is not None:
                return from_internal(key, v, ob)
    if time is not None:
        fc = _cb().fcurve(ob, key)
        if fc is not None:
            v = from_internal(key, fc.evaluate(float(time)), ob)
            return v if not key.startswith(_cb().CUSTOM_PREFIX) else type(_cb().get_value(ob, key))(v)
    value = _cb().get_value(ob, key)
    kind = _cb().channel_path(key, ob)[2]
    if kind == "LOC":
        return _from_bu(value)
    if kind == "ROT":
        return _from_rad(value)
    return bool(value) if kind == "VIS" else value


def _set_key(ob, key, value):
    kind = _cb().channel_path(key, ob)[2]
    if kind == "LOC":
        value = _to_bu(value)
    elif kind == "ROT":
        value = _to_rad(value)
    _cb().set_value(ob, key, value)


def _limits(ob, name):
    from ..operators import rig_tools
    _kind, use_min, lo, use_max, hi, _default = rig_tools.limits(ob, name)
    return (lo if use_min else None), (hi if use_max else None)


def _keyable(ob, key):
    cb = _cb()
    return cb.is_keyable(ob, key) and not cb.is_hidden(ob, key)


def _set_channel_state(ob, key, keyable=None, channel_box=None):
    """Maya Channel Control: keyable (shown), nonkeyable displayed (``-cb 1``) or hidden (``-k 0``)."""
    cb = _cb()
    hidden = [k for k in cb._flag_list(ob, cb.HIDDEN_PROP) if k != key]
    nonkey = [k for k in cb._flag_list(ob, cb.NONKEYABLE_PROP) if k != key]
    if keyable is False:
        hidden.append(key)
        nonkey.append(key)
    elif keyable is None:
        if cb.is_hidden(ob, key):
            hidden.append(key)
        if not cb.is_keyable(ob, key):
            nonkey.append(key)
    if channel_box is not None:
        hidden = [k for k in hidden if k != key] if channel_box else hidden + [key]
        if channel_box:
            nonkey.append(key)
    cb._set_flag_list(ob, cb.HIDDEN_PROP, hidden)
    cb._set_flag_list(ob, cb.NONKEYABLE_PROP, nonkey)


_MATRIX_ATTRS = {"worldMatrix": True, "wm": True, "matrix": False, "m": False}


def getAttr(attr, **kwargs):
    f = _Flags("getAttr", kwargs)
    lock = f.get("lock", "l", False)
    keyable = f.get("keyable", "k", False)
    in_cb = f.get("channelBox", "cb", False)
    typ = f.get("type", "typ", False)
    time = f.get("time", "t")
    f.get("asString", "asString", False)
    f.done()
    ob, name = _split_attr(attr)
    keys = channel_keys(ob, name)
    first = keys[0] if keys else None
    if lock:
        return bool(first and _cb().is_locked(ob, first))
    if keyable:
        return bool(first) and _keyable(ob, first)
    if in_cb:
        cb = _cb()
        return bool(first) and not cb.is_keyable(ob, first) and not cb.is_hidden(ob, first)
    if name in _MATRIX_ATTRS:
        bpy.context.view_layer.update()
        return "matrix" if typ else _flat_matrix(maya_world(ob) if _MATRIX_ATTRS[name] else maya_local(ob))
    if name in ("rotateOrder", "ro"):
        return "enum" if typ else rotate_order_index(ob)
    if name in ("inheritsTransform", "it"):
        return "bool" if typ else True
    if keys is None:
        from . import cmds_shape_attrs
        value = cmds_shape_attrs.get(ob, name, typ)       # camera / locator shape attributes
        if value is not None:
            return value
        raise ValueError(f"No attribute '{name}' on {ob.name}")
    if typ:
        if len(keys) == 3:
            return "double3"
        v = _get_key(ob, first)
        return "bool" if isinstance(v, bool) else "long" if isinstance(v, int) else \
            "string" if isinstance(v, str) else "doubleLinear" if name in ("tx", "ty", "tz") or \
            name.startswith("translate") else "doubleAngle" if name.startswith(("r", "rotate")) and len(name) <= 7 \
            else "double"
    if len(keys) == 3:
        return [tuple(_get_key(ob, k, time) for k in keys)]
    return _get_key(ob, first, time)


def setAttr(attr, *values, **kwargs):
    f = _Flags("setAttr", kwargs)
    lock = f.get("lock", "l")
    keyable = f.get("keyable", "k")
    in_cb = f.get("channelBox", "cb")
    f.get("type", "typ")
    f.done()
    ob, name = _split_attr(attr)
    keys = channel_keys(ob, name)
    if name in ("rotateOrder", "ro"):
        v = list(_flatten(values))
        if v:
            euler = tuple(ob.rotation_euler)
            ob.rotation_mode = rotation_mode_of(v[0])
            ob.rotation_euler = euler       # Maya keeps the rotate values (Blender would convert them)
        return None
    if keys is None and (lock is not None or keyable is not None or in_cb is not None):
        raise ValueError(f"No attribute '{name}' on {ob.name}")
    if lock is not None and keys:
        for k in keys:
            if k != "v":
                _cb().set_locked(ob, k, bool(lock))
    if (keyable is not None or in_cb is not None) and keys:
        for k in keys:
            _set_channel_state(ob, k, None if keyable is None else bool(keyable),
                               None if in_cb is None else bool(in_cb))
    if not values:
        return None
    values = list(_flatten(values))
    if keys is None:
        from . import cmds_shape_attrs
        if cmds_shape_attrs.set_(ob, name, values):       # camera / locator shape attributes
            return None
        raise ValueError(f"No attribute '{name}' on {ob.name}")
    if len(values) != len(keys):
        raise ValueError(f"setAttr {attr}: expected {len(keys)} value(s), got {len(values)}")
    for k, v in zip(keys, values):
        if _cb().is_locked(ob, k):
            raise RuntimeError(f"The attribute '{ob.name}.{name}' is locked or connected and cannot be modified.")
        if k.startswith(_cb().CUSTOM_PREFIX) and isinstance(v, (int, float)) and not isinstance(v, bool):
            # Maya refuses a value outside the attribute's limits (Maya: "past its maximum value of 10")
            lo, hi = _limits(ob, k[len(_cb().CUSTOM_PREFIX):])
            if hi is not None and v > hi:
                raise RuntimeError(f"setAttr: Cannot set the attribute '{ob.name}.{name}' past its maximum value "
                                   f"of {hi:g}.")
            if lo is not None and v < lo:
                raise RuntimeError(f"setAttr: Cannot set the attribute '{ob.name}.{name}' past its minimum value "
                                   f"of {lo:g}.")
        _set_key(ob, k, v)
    return None


_ATTR_TYPES = {"double": 'FLOAT', "float": 'FLOAT', "doubleLinear": 'FLOAT', "doubleAngle": 'FLOAT',
               "long": 'INT', "short": 'INT', "byte": 'INT', "bool": 'BOOL'}


def addAttr(*args, **kwargs):
    """``addAttr -ln speed -at double -min 0 -max 10 -dv 2 -k 1``: a custom property (Channel Box extra attribute,
    like Modify > Add Attribute). Without ``-k`` the attribute is hidden and not keyable, as in Maya."""
    f = _Flags("addAttr", kwargs)
    long = f.get("longName", "ln")
    f.get("shortName", "sn")
    f.get("niceName", "nn")
    at = f.get("attributeType", "at")
    dt = f.get("dataType", "dt")
    lo = f.get("minValue", "min")
    hi = f.get("maxValue", "max")
    dv = f.get("defaultValue", "dv")
    keyable = f.get("keyable", "k", False)
    f.get("hidden", "h", False)
    f.done()
    if not long:
        raise RuntimeError("addAttr: a long name (ln) is needed")
    from ..operators import rig_tools
    for ob in _objects(args):
        if long in ob.keys():
            raise RuntimeError(f"Found a duplicate attribute name '{long}' on {ob.name}")
        if dt in ("string",):
            ob[long] = str(dv or "")
            continue
        kind = _ATTR_TYPES.get(at or "double")
        if kind is None:
            raise RuntimeError(f"addAttr: attribute type '{at}' is not supported (double, long, bool)")
        cast = bool if kind == 'BOOL' else int if kind == 'INT' else float
        ob[long] = cast(dv if dv is not None else 0)
        rig_tools.set_limits(ob, long, kind, lo is not None, lo or 0, hi is not None, hi or 0, cast(dv or 0))
        _set_channel_state(ob, _cb().CUSTOM_PREFIX + long, bool(keyable))
    return None


# --- creation (Maya naming: pCube1 / pCubeShape1 / polyCube1) ----------------------

# Maya flags (long, short) -> creation node attribute; the bare command's defaults where they differ from the Create
# menu's (polyCylinder caps 0, unlike the menu's 1; Create UVs: polyCube 3 Normalize Collectively, polyCylinder /
# polyCone 2 Normalize, polyPlane 1 0..1 both ways; the menu's 4 / 3 / 2 keep the aspect ratio)
_UV_FLAG = ("createUVs", "cuv")
_PRIM_FLAGS = {
    "polyCube": ('CUBE', {"createUVs": 3},
                 (("width", "w"), ("height", "h"), ("depth", "d"), ("subdivisionsX", "sx", "subdivisionsWidth"),
                  ("subdivisionsY", "sy", "subdivisionsHeight"), ("subdivisionsZ", "sz", "subdivisionsDepth"),
                  ("subdivisionsWidth", "sw"), ("subdivisionsHeight", "sh"), ("subdivisionsDepth", "sd"),
                  ("heightBaseline", "hb"), _UV_FLAG)),
    "polySphere": ('SPHERE', {}, (("radius", "r"), ("subdivisionsAxis", "sa"), ("subdivisionsX", "sx", "subdivisionsAxis"),
                                 ("subdivisionsHeight", "sh"), ("subdivisionsY", "sy", "subdivisionsHeight"),
                                 ("heightBaseline", "hb"), _UV_FLAG)),
    "polyCylinder": ('CYLINDER', {"subdivisionsCaps": 0, "createUVs": 2},
                     (("radius", "r"), ("height", "h"), ("subdivisionsAxis", "sa"), ("subdivisionsX", "sx", "subdivisionsAxis"),
                      ("subdivisionsHeight", "sh"), ("subdivisionsY", "sy", "subdivisionsHeight"),
                      ("subdivisionsCaps", "sc"), ("subdivisionsZ", "sz", "subdivisionsCaps"), ("roundCap", "rcp"),
                      ("heightBaseline", "hb"), _UV_FLAG)),
    "polyCone": ('CONE', {"createUVs": 2},
                 (("radius", "r"), ("height", "h"), ("subdivisionsAxis", "sa"), ("subdivisionsX", "sx", "subdivisionsAxis"),
                  ("subdivisionsHeight", "sh"), ("subdivisionsY", "sy", "subdivisionsHeight"),
                  ("subdivisionsCap", "sc"), ("subdivisionsZ", "sz", "subdivisionsCap"), ("roundCap", "rcp"),
                  ("heightBaseline", "hb"), _UV_FLAG)),
    "polyTorus": ('TORUS', {}, (("radius", "r"), ("sectionRadius", "sr"), ("twist", "tw"), ("subdivisionsAxis", "sa"),
                                ("subdivisionsX", "sx", "subdivisionsAxis"), ("subdivisionsHeight", "sh"),
                                ("subdivisionsY", "sy", "subdivisionsHeight"), ("heightBaseline", "hb"), _UV_FLAG)),
    "polyPlane": ('PLANE', {"createUVs": 1}, (("width", "w"), ("height", "h"), ("subdivisionsX", "sx", "subdivisionsWidth"),
                               ("subdivisionsY", "sy", "subdivisionsHeight"), ("subdivisionsWidth", "sw"),
                               ("subdivisionsHeight", "sh"), _UV_FLAG)),
    "polyPrism": ('PRISM', {}, (("length", "l"), ("sideLength", "w"), ("numberOfSides", "ns"),
                                ("subdivisionsHeight", "sh"), ("subdivisionsCaps", "sc"), _UV_FLAG)),
    "polyPyramid": ('PYRAMID', {}, (("sideLength", "w"), ("numberOfSides", "ns"), ("subdivisionsHeight", "sh"),
                                    ("subdivisionsCaps", "sc"), _UV_FLAG)),
    "polyPipe": ('PIPE', {}, (("radius", "r"), ("height", "h"), ("thickness", "t"), ("subdivisionsAxis", "sa"),
                              ("subdivisionsHeight", "sh"), ("subdivisionsCaps", "sc"), ("roundCap", "rcp"),
                              _UV_FLAG)),
    "polyHelix": ('HELIX', {}, (("coils", "c"), ("height", "h"), ("width", "w"), ("radius", "r"),
                                ("subdivisionsAxis", "sa"), ("subdivisionsCoil", "sco"), ("subdivisionsCaps", "sc"),
                                ("roundCap", "rcp"), ("direction", "d"), _UV_FLAG)),
    "polyPlatonic": ('PLATONIC', {}, (("primitive", "primitive"), ("subdivisionMode", "subdivisionMode"),
                                      ("subdivisions", "subdivisions"), ("radius", "r"),
                                      ("sphericalInflation", "sphericalInflation"), _UV_FLAG)),
}


def _primitive(cmd, kwargs):
    """Build a Maya primitive with its creation node (operators/prim_history.py): returns
    [transform, node] like Maya, or [transform] with constructionHistory off."""
    from ..operators import prim_history
    kind, values, flags = _PRIM_FLAGS[cmd]
    f = _Flags(cmd, kwargs)
    values = dict(values)
    for spec in flags:
        long, short = spec[0], spec[1]
        v = f.get(long, short)
        if v is not None:
            values[spec[2] if len(spec) > 2 else long] = v
    ax = f.get("axis", "ax")
    if ax is not None:
        values.update(axisX=ax[0], axisY=ax[1], axisZ=ax[2])
    name = f.get("name", "n")
    ch = f.get("constructionHistory", "ch", True)
    f.done()
    ob = prim_history.create_object(bpy.context, kind, values)
    new_rotation_mode(ob)
    node = prim_history.node_dict(prim_history.owner_of(ob))["name"]
    if name:
        # Maya: -n pCube with pCube1 present = pCube / pCubeShape; -n pCube1 taken -> pCube2 / pCube2Shape
        ob.name = unique_name(str(name), exclude=ob)
        ob.data.name = f"{ob.name}Shape"
    if not ch:
        prim_history.drop(ob)
        return [ob.name]
    return [ob.name, node]


def polyCube(**kwargs):
    return _primitive("polyCube", kwargs)


def polySphere(**kwargs):
    return _primitive("polySphere", kwargs)


def polyCylinder(**kwargs):
    return _primitive("polyCylinder", kwargs)


def polyPlane(**kwargs):
    return _primitive("polyPlane", kwargs)


def polyCone(**kwargs):
    return _primitive("polyCone", kwargs)


def polyPrism(**kwargs):
    return _primitive("polyPrism", kwargs)


def polyPyramid(**kwargs):
    return _primitive("polyPyramid", kwargs)


def polyPipe(**kwargs):
    return _primitive("polyPipe", kwargs)


def polyHelix(**kwargs):
    return _primitive("polyHelix", kwargs)


def polyPlatonic(**kwargs):
    return _primitive("polyPlatonic", kwargs)


def polyTorus(**kwargs):
    return _primitive("polyTorus", kwargs)


# Scene, DAG, animation and file commands live in their own modules (they use the helpers above).
from .cmds_dag import (delete, rename, objExists, listRelatives, parent, group, duplicate,  # noqa: E402
                       spaceLocator)
from .cmds_anim import currentTime, setKeyframe, cutKey, keyframe, playbackOptions  # noqa: E402
from .cmds_file import file  # noqa: E402,A001
from .cmds_rig import (makeIdentity, parentConstraint, pointConstraint, orientConstraint,  # noqa: E402
                       scaleConstraint, aimConstraint, joint, connectAttr, disconnectAttr, isConnected,
                       listConnections, connectionInfo)
from .cmds_misc import (nodeType, objectType, attributeQuery, currentUnit, sets, shadingNode,  # noqa: E402
                        polyExtrudeFacet, polyEvaluate, exactWorldBoundingBox, listHistory, camera)
from .cmds_poly_ops import (polyBevel3, polyBevel, polySmooth, polyUnite, polyAutoProjection,  # noqa: E402
                           polyPlanarProjection, polyTriangulate, polyReduce)
from .cmds_dag_ops import ungroup, instance, matchTransform, polyCBoolOp  # noqa: E402
# deformers / skin / IK (cmds_deform_ops.py); its aimConstraint adds -worldUpType object
from .cmds_deform_ops import (skinCluster, skinPercent, copySkinWeights, cluster, percent,  # noqa: E402
                              nonLinear, lattice, blendShape, ikHandle, poleVectorConstraint, aimConstraint)
from .cmds_deform_ops import _set_keyframe_wrapper  # noqa: E402
setKeyframe = _set_keyframe_wrapper(setKeyframe)
__all__ += ["skinCluster", "skinPercent", "copySkinWeights", "cluster", "percent", "nonLinear", "lattice",
            "blendShape", "ikHandle", "poleVectorConstraint"]
# component editing (cmds_poly_ops2.py)
from . import cmds_poly_ops2 as _poly_ops2  # noqa: E402
globals().update({_n: getattr(_poly_ops2, _n) for _n in _poly_ops2.__all__})
__all__ += _poly_ops2.__all__
# pointPosition, displaySmoothness, polyEditEdgeFlow, polyClean, polyRemesh, polyRetopo, xform -q on components
from . import cmds_poly_ops3 as _poly_ops3  # noqa: E402
globals().update({_n: getattr(_poly_ops3, _n) for _n in _poly_ops3.__all__})
__all__ += [_n for _n in _poly_ops3.__all__ if _n not in __all__]
_poly_ops3._extend_shim()
# selection: select / ls extensions, polySelect, polyListComponentConversion (cmds_select_ops.py)
from . import cmds_select_ops as _select_ops  # noqa: E402
globals().update({_n: getattr(_select_ops, _n) for _n in _select_ops.__all__})
__all__ += _select_ops.__all__
# attributes: enum / compound / typed addAttr, listAttr (cmds_attr_ops.py)
from . import cmds_attr_ops as _attr_ops  # noqa: E402
globals().update({_n: getattr(_attr_ops, _n) for _n in _attr_ops.__all__})
__all__ += _attr_ops.__all__
# namespace / namespaceInfo, align, curve (cmds_edit_ops.py); new nodes go into the current namespace
from . import cmds_edit_ops as _edit_ops  # noqa: E402
globals().update({_n: getattr(_edit_ops, _n) for _n in _edit_ops.__all__})
__all__ += _edit_ops.__all__
_edit_ops._extend_shim()
# key / animation commands: keyTangent, copyKey, pasteKey, scaleKey, setInfinity, bakeResults, expression,
# setDrivenKeyframe (cmds_anim_ops.py)
from . import cmds_anim_ops as _anim_ops  # noqa: E402
globals().update({_n: getattr(_anim_ops, _n) for _n in _anim_ops.__all__})
__all__ += _anim_ops.__all__
# UV commands, material assignment (sets -forceElement / -renderable, hyperShade -assign) (cmds_uv_ops.py)
from . import cmds_uv_ops as _uv_ops  # noqa: E402
globals().update({_n: getattr(_uv_ops, _n) for _n in _uv_ops.__all__})
__all__ += [_n for _n in _uv_ops.__all__ if _n not in __all__]
# camera -q / -e, keys on camera shape attributes (cmds_camera_ops.py)
from . import cmds_camera_ops as _camera_ops  # noqa: E402
_camera_ops._extend_shim()
# Maya material attributes, ls -materials, shading group connections (cmds_material_ops.py)
from . import cmds_material_ops as _material_ops  # noqa: E402
_material_ops._extend_shim()
# NURBS primitives, nurbsToPoly, textCurves, bakePartialHistory (cmds_nurbs_ops.py)
from . import cmds_nurbs_ops as _nurbs_ops  # noqa: E402
globals().update({_n: getattr(_nurbs_ops, _n) for _n in _nurbs_ops.__all__})
__all__ += [_n for _n in _nurbs_ops.__all__ if _n not in __all__]
# Hypershade textures / utilities (shadingNode, connections, evaluation) (cmds_shading_nodes.py)
from . import cmds_shading_nodes as _shading_nodes  # noqa: E402
_shading_nodes._extend_shim()
# Render Settings nodes defaultRenderGlobals / defaultResolution (cmds_render_globals.py)
from . import cmds_render_globals as _render_globals  # noqa: E402
_render_globals._extend_shim()
# display attributes, hide / showHidden / toggle / polyOptions, ls -assemblies / -visible (cmds_display_ops.py)
from . import cmds_display_ops as _display_ops  # noqa: E402
globals().update({_n: getattr(_display_ops, _n) for _n in _display_ops.__all__})
__all__ += [_n for _n in _display_ops.__all__ if _n not in __all__]
_display_ops._extend_shim()
# rig / animation additions: deformers (cmds_deform_ops2.py), animation layers, character sets, Graph Editor
# commands (cmds_anim_ops2.py)
from . import cmds_deform_ops2 as _deform_ops2  # noqa: E402
from . import cmds_anim_ops2 as _anim_ops2  # noqa: E402
from . import cmds_rig_ops2 as _rig_ops2  # noqa: E402   geometry / normal / tangent constraints
for _mod in (_deform_ops2, _anim_ops2, _rig_ops2):
    globals().update({_n: getattr(_mod, _n) for _n in _mod.__all__})
    __all__ += [_n for _n in _mod.__all__ if _n not in __all__]
    _mod._extend_shim()
del _mod
# NURBS curve / surface editing and creation commands, curve / surface queries (cmds_curve_ops.py)
from . import cmds_curve_ops as _curve_ops  # noqa: E402
globals().update({_n: getattr(_curve_ops, _n) for _n in _curve_ops.__all__})
__all__ += [_n for _n in _curve_ops.__all__ if _n not in __all__]
_curve_ops._extend_shim()
# Spin Edge, Transform Component, Slide / Offset / Merge Edge, Cut, Transfer, Lock Normals, UV sets,
# polySelectConstraint, polyInfo (cmds_poly_ops4.py)
from . import cmds_poly_ops4 as _poly_ops4  # noqa: E402
globals().update({_n: getattr(_poly_ops4, _n) for _n in _poly_ops4.__all__})
__all__ += [_n for _n in _poly_ops4.__all__ if _n not in __all__]
_poly_ops4._extend_shim()
# display layers: createDisplayLayer, editDisplayLayerMembers, layer node attributes (cmds_layers_ops.py); DAG /
# sets / node attribute additions: parent -add / -shape, sets with components and -union / -intersection,
# partition, history node attributes, joint keys (cmds_dag_ops2.py)
from . import cmds_layers_ops as _layers_ops  # noqa: E402
from . import cmds_dag_ops2 as _dag_ops2  # noqa: E402
for _mod in (_layers_ops, _dag_ops2):
    globals().update({_n: getattr(_mod, _n) for _n in _mod.__all__})
    __all__ += [_n for _n in _mod.__all__ if _n not in __all__]
    _mod._extend_shim()
del _mod

# batch-7 parity: findKeyframe / mute (cmds_key_ops.py), sound / audio nodes (cmds_audio_ops.py), lightlink and
# legacy render layers (cmds_render_layers.py)
from . import cmds_key_ops as _key_ops  # noqa: E402
from . import cmds_audio_ops as _audio_ops  # noqa: E402
from . import cmds_render_layers as _render_layers  # noqa: E402
from . import cmds_cache_ops as _cache_ops  # noqa: E402   loadPlugin, AbcExport / AbcImport
for _mod in (_key_ops, _audio_ops, _render_layers, _cache_ops):
    globals().update({_n: getattr(_mod, _n) for _n in _mod.__all__})
    __all__ += [_n for _n in _mod.__all__ if _n not in __all__]
    _mod._extend_shim()
del _mod
# Maya 2027 skin layers: ngst2Layers and the ngst2SkinLayerData node (cmds_skinlayer_ops.py)
from . import cmds_skinlayer_ops as _skinlayer_ops  # noqa: E402
globals().update({_n: getattr(_skinlayer_ops, _n) for _n in _skinlayer_ops.__all__})
__all__ += [_n for _n in _skinlayer_ops.__all__ if _n not in __all__]
_skinlayer_ops._extend_shim()
# parity round 4 rig: insertJoint, disconnectJoint, connectJoint, reroot, dagPose, jointDisplayScale,
# pointOnPolyConstraint, pointCurveConstraint (cmds_rig_ops3.py)
from . import cmds_rig_ops3 as _rig_ops3  # noqa: E402
globals().update({_n: getattr(_rig_ops3, _n) for _n in _rig_ops3.__all__})
__all__ += [_n for _n in _rig_ops3.__all__ if _n not in __all__]
_rig_ops3._extend_shim()
# misc commands and flags: deleteAttr, distanceDimension, annotate, color, undoInfo / undo / redo, xform -ztp / -roo,
# playbackOptions -loop, camera -n (cmds_misc_ops2.py); AFTER_COMMAND: hooks run after each top-level command
AFTER_COMMAND = []
_DEPTH = [0]
from . import cmds_misc_ops2 as _misc_ops2  # noqa: E402
globals().update({_n: getattr(_misc_ops2, _n) for _n in _misc_ops2.__all__})
__all__ += [_n for _n in _misc_ops2.__all__ if _n not in __all__]
_misc_ops2._extend_shim()
# round 4: polygon primitives / colour sets / Create Polygon / Make Hole / Camera-based / Polygon Edges to Curve
# (cmds_poly_ops5.py); curve / surface commands: duplicateCurve, hardenPointCurve, curveIntersect,
# nurbsCurveToBezier, duplicateSurface, attachSurface, detachSurface, closeSurface, bevelPlus (cmds_curve_ops2.py)
from . import cmds_poly_ops5 as _poly_ops5  # noqa: E402
from . import cmds_curve_ops2 as _curve_ops2  # noqa: E402
for _mod in (_poly_ops5, _curve_ops2):
    globals().update({_n: getattr(_mod, _n) for _n in _mod.__all__})
    __all__ += [_n for _n in _mod.__all__ if _n not in __all__]
    _mod._extend_shim()
del _mod
# Hypershade Edit: duplicate of materials / shading nodes, Delete Unused, Delete All Materials (cmds_hypershade_ops.py)
from . import cmds_hypershade_ops as _hypershade_ops  # noqa: E402
_hypershade_ops._extend_shim()
# batch-9 rig: joint labelling / Set Rest Position runtime commands, controller, character subcharacter sets
# (wraps cmds_anim_ops2.character), constraint rest attributes (cmds_rig_ops4.py)
from . import cmds_rig_ops4 as _rig_ops4  # noqa: E402
_rig_ops4._extend_shim()
globals().update({_n: getattr(_rig_ops4, _n) for _n in _rig_ops4.__all__})
__all__ += [_n for _n in _rig_ops4.__all__ if _n not in __all__]
# batch-9 Graph Editor: rotationInterpolation, HoldCurrentKeys; filterCurve's resample / keyReducer / keySync /
# gaussian / butterworth / peakRemover (cmds_graph_ops.py)
from . import cmds_graph_ops as _graph_ops  # noqa: E402
_graph_ops._extend_shim()
globals().update({_n: getattr(_graph_ops, _n) for _n in _graph_ops.__all__})
__all__ += [_n for _n in _graph_ops.__all__ if _n not in __all__]
# batch-8/9 UV: polyMapDel, polyMergeUV, polyMapSew, polyContourProjection, polyForceUV, SplitUV,
# CreateUVShellAlongBorder (cmds_uv_ops2.py)
from . import cmds_uv_ops2 as _uv_ops2  # noqa: E402
globals().update({_n: getattr(_uv_ops2, _n) for _n in _uv_ops2.__all__})
__all__ += [_n for _n in _uv_ops2.__all__ if _n not in __all__]
# Bezier anchors: bezierAnchorPreset, bezierAnchorState (cmds_curve_ops3.py)
from . import cmds_curve_ops3 as _curve_ops3  # noqa: E402
globals().update({_n: getattr(_curve_ops3, _n) for _n in _curve_ops3.__all__})
__all__ += [_n for _n in _curve_ops3.__all__ if _n not in __all__]
# Graph Editor key selection (selectKey), buffer curves (bufferCurve), Trax clips (clip) (cmds_key_ops2.py)
from . import cmds_key_ops2 as _key_ops2  # noqa: E402
_key_ops2._extend_shim()
globals().update({_n: getattr(_key_ops2, _n) for _n in _key_ops2.__all__})
__all__ += [_n for _n in _key_ops2.__all__ if _n not in __all__]

# rig follow-ups of parity batch 10: aliasAttr, blendShape -flipTarget / -mirrorTarget, sculptTarget (cmds_rig_ops5.py)
from . import cmds_rig_ops5 as _rig_ops5  # noqa: E402
_rig_ops5._extend_shim()
globals().update({_n: getattr(_rig_ops5, _n) for _n in _rig_ops5.__all__})
__all__ += [_n for _n in _rig_ops5.__all__ if _n not in __all__]

# Edit Mesh runtime commands on the selection: SmartExtrude (cmds_poly_ops6.py)
from . import cmds_poly_ops6 as _poly_ops6  # noqa: E402
globals().update({_n: getattr(_poly_ops6, _n) for _n in _poly_ops6.__all__})
__all__ += [_n for _n in _poly_ops6.__all__ if _n not in __all__]

# batch-10 UV Editor runtime commands (Gather / Distribute / Linear Align / Map Border / Straighten Shell / Cycle /
# Stitch Together / Create Shell (Grid) / Copy / Paste ...) and polyCopyUV (cmds_uv_ops3.py)
from . import cmds_uv_ops3 as _uv_ops3  # noqa: E402
globals().update({_n: getattr(_uv_ops3, _n) for _n in _uv_ops3.__all__})
__all__ += [_n for _n in _uv_ops3.__all__ if _n not in __all__]
# MEL procedures (not runtime commands) the shim has as commands: maya.mel.eval may run them bare
MEL_PROCS = tuple(globals().get("MEL_PROCS", ())) + _uv_ops3.MEL_PROCS

# parity round 5: imagePlane, blendShape on the base alone, CreateBlendShape / AddSelectionAsTargetShape,
# transferShadingSets / TransferShadingSets and per-face shading-group members, joint displayLocalAxis
# (cmds_r5_ops.py)
from . import cmds_r5_ops as _r5_ops  # noqa: E402
_r5_ops._extend_shim()
globals().update({_n: getattr(_r5_ops, _n) for _n in _r5_ops.__all__})
__all__ += [_n for _n in _r5_ops.__all__ if _n not in __all__]

# parity round 6 (mesh): polyAverageVertex, polySetToFaceNormal, polyAverageNormal, polyMergeVertex
# -mergeToComponents, MergeToCenter, DetachComponent, ChamferVertex, ConformPolygon (cmds_r6a_ops.py)
from . import cmds_r6a_ops as _r6a_ops  # noqa: E402
_r6a_ops._extend_shim()
globals().update({_n: getattr(_r6a_ops, _n) for _n in _r6a_ops.__all__})
__all__ += [_n for _n in _r6a_ops.__all__ if _n not in __all__]

# parity round 6 (curves): fitBspline, alignCurve, LockCurveLength / UnlockCurveLength, move of a locked curve's CVs
# (cmds_r6c_ops.py)
from . import cmds_r6c_ops as _r6c_ops  # noqa: E402
_r6c_ops._extend_shim()
globals().update({_n: getattr(_r6c_ops, _n) for _n in _r6c_ops.__all__})
__all__ += [_n for _n in _r6c_ops.__all__ if _n not in __all__]

# parity round 6 (select / display / modify / keys): SelectSimilar, ConvertSelectionToShellBorder, SelectAllWires,
# ConnectNodeToIKFK, Disable / EnableConstraints, makeLive, DeleteAllImagePlanes, geomToBBox (cmds_r6b_ops.py)
from . import cmds_r6b_ops as _r6b_ops  # noqa: E402
globals().update({_n: getattr(_r6b_ops, _n) for _n in _r6b_ops.__all__})
__all__ += [_n for _n in _r6b_ops.__all__ if _n not in __all__]

# parity round 7: CutCurve, Symmetrize, FlipMesh (cmds_r7a_ops.py)
from . import cmds_r7a_ops as _r7a_ops  # noqa: E402
globals().update({_n: getattr(_r7a_ops, _n) for _n in _r7a_ops.__all__})
__all__ += [_n for _n in _r7a_ops.__all__ if _n not in __all__]

# parity round 7 (modeling / deformers): polyUnsmooth, CreateJiggleDeformer (cmds_r7b_ops.py)
from . import cmds_r7b_ops as _r7b_ops  # noqa: E402
_r7b_ops._extend_shim()
globals().update({_n: getattr(_r7b_ops, _n) for _n in _r7b_ops.__all__})
__all__ += [_n for _n in _r7b_ops.__all__ if _n not in __all__]

# parity round 7 (algorithm probes): nodeType / objExists / ls know the Sweep Mesh node (cmds_r7p_ops.py)
from . import cmds_r7p_ops as _r7p_ops  # noqa: E402
_r7p_ops._extend_shim()
globals().update({_n: getattr(_r7p_ops, _n) for _n in _r7p_ops.__all__})
__all__ += [_n for _n in _r7p_ops.__all__ if _n not in __all__]

# parity coverage batch 11: blendShape -e -rm, combinationShape, lattice -e -latticeReset / -removeTweaks,
# MakeShadowLinks, ToggleJointLabels, OptimizeScene (cmds_cov11_ops.py)
from . import cmds_cov11_ops as _cov11_ops  # noqa: E402
_cov11_ops._extend_shim()
globals().update({_n: getattr(_cov11_ops, _n) for _n in _cov11_ops.__all__})
__all__ += [_n for _n in _cov11_ops.__all__ if _n not in __all__]

# parity round 9: deformer edits (wire, wrap, blendShape selection, morph, curve warp, skin) (cmds_r9def_ops.py)
from . import cmds_r9def_ops as _r9def_ops  # noqa: E402
_r9def_ops._extend_shim()
globals().update({_n: getattr(_r9def_ops, _n) for _n in _r9def_ops.__all__})
__all__ += [_n for _n in _r9def_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r9def_ops.MEL_PROCS

# parity round 9: Trax / time warp / Graph Editor / Bezier / arcs / playback (cmds_r9def_b_ops.py)
from . import cmds_r9def_b_ops as _r9def_b_ops  # noqa: E402
_r9def_b_ops._extend_shim()
globals().update({_n: getattr(_r9def_b_ops, _n) for _n in _r9def_b_ops.__all__})
__all__ += [_n for _n in _r9def_b_ops.__all__ if _n not in __all__]

# parity round 9: display, LOD, lighting, texturing, constrain runtime commands (cmds_r9def_c_ops.py)
from . import cmds_r9def_c_ops as _r9def_c_ops  # noqa: E402
_r9def_c_ops._extend_shim()
globals().update({_n: getattr(_r9def_c_ops, _n) for _n in _r9def_c_ops.__all__})
__all__ += [_n for _n in _r9def_c_ops.__all__ if _n not in __all__]

# parity round 9: Surfaces menu tools and curves on surfaces (cmds_srf_ops.py)
from . import cmds_srf_ops as _srf_ops  # noqa: E402
_srf_ops._extend_shim()
globals().update({_n: getattr(_srf_ops, _n) for _n in _srf_ops.__all__})
__all__ += [_n for _n in _srf_ops.__all__ if _n not in __all__]

# parity round 9: dynamics: fields, legacy rigid bodies, particles / nParticles, nCloth, Fire, Select / Delete All
# by Type (cmds_dyn_ops.py)
from . import cmds_dyn_ops as _dyn_ops  # noqa: E402
_dyn_ops._extend_shim()
globals().update({_n: getattr(_dyn_ops, _n) for _n in _dyn_ops.__all__})
__all__ += [_n for _n in _dyn_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _dyn_ops.MEL_PROCS

# parity round 10b: Modify > Convert > Displacement to Polygons (cmds_r10b_ops.py)
from . import cmds_r10b_ops as _r10b_ops  # noqa: E402
_r10b_ops._extend_shim()
globals().update({_n: getattr(_r10b_ops, _n) for _n in _r10b_ops.__all__})
__all__ += [_n for _n in _r10b_ops.__all__ if _n not in __all__]

# parity coverage batch 12: Hypershade utility / texture nodes, Display NURBS / transform / lattice toggles, Per
# Camera Visibility, Delete / Select All by Type, time warp, IK handle snap, Assign Favorite Material
# (cmds_cov12_ops.py)
from . import cmds_cov12_ops as _cov12_ops  # noqa: E402
_cov12_ops._extend_shim()
globals().update({_n: getattr(_cov12_ops, _n) for _n in _cov12_ops.__all__})
__all__ += [_n for _n in _cov12_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov12_ops.MEL_PROCS

# parity round 11a: Display > Polygons toggles, Select Lights Illuminating / Shadowing, vertex faces, UV Back-Facing /
# Overlapping / Orient / Randomize Shells, Snap 2 / 3 Points, intermediateObject (cmds_r11a_ops.py)
from . import cmds_r11a_ops as _r11a_ops  # noqa: E402
_r11a_ops._extend_shim()
globals().update({_n: getattr(_r11a_ops, _n) for _n in _r11a_ops.__all__})
__all__ += [_n for _n in _r11a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r11a_ops.MEL_PROCS

# parity round 11b: follicle / brush / container / fluid nodes, Construction Plane, Volume Primitives / Light, Add
# Tweak, Assign Invisible Faces, Bake Topology To Targets, Animated Sweep, Smooth Proxy display (cmds_r11b_ops.py)
from . import cmds_r11b_ops as _r11b_ops  # noqa: E402
_r11b_ops._extend_shim()
globals().update({_n: getattr(_r11b_ops, _n) for _n in _r11b_ops.__all__})
__all__ += [_n for _n in _r11b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r11b_ops.MEL_PROCS

# parity coverage batch 13: workspace, grid, Transfer Attribute Values, Evaluate Nodes, Position Along Curve,
# deformer weights mirror / export / import, nonLinear -edit, time slider bookmarks, curve colours (cmds_cov13_ops.py)
from . import cmds_cov13_ops as _cov13_ops  # noqa: E402
_cov13_ops._extend_shim()
globals().update({_n: getattr(_cov13_ops, _n) for _n in _cov13_ops.__all__})
__all__ += [_n for _n in _cov13_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov13_ops.MEL_PROCS

# parity round 12a: parentConstraint -skipTranslate / -skipRotate, aimConstraint objectrotation, mesh option variants
# (cmds_r12a_ops.py)
from . import cmds_r12a_ops as _r12a_ops  # noqa: E402
_r12a_ops._extend_shim()
globals().update({_n: getattr(_r12a_ops, _n) for _n in _r12a_ops.__all__})
__all__ += [_n for _n in _r12a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r12a_ops.MEL_PROCS

# parity round 12b: selectMode / selectType / ls -hilite and the Select > Components masks, optionVar and the Heads Up
# Display toggles, animCurve nodes, Alembic Export All / Selection, Trax clip -copy / -paste (cmds_r12b_ops.py)
from . import cmds_r12b_ops as _r12b_ops  # noqa: E402
_r12b_ops._extend_shim()
globals().update({_n: getattr(_r12b_ops, _n) for _n in _r12b_ops.__all__})
__all__ += [_n for _n in _r12b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r12b_ops.MEL_PROCS

# parity coverage batch 14: File > Create Reference / Reference Editor, Export All / Selection, Import, assets,
# Hypershade utility data nodes, Display polygon / NURBS options, Stepped Preview, layer overrides (cmds_cov14_ops.py)
from . import cmds_cov14_ops as _cov14_ops  # noqa: E402
_cov14_ops._extend_shim()
globals().update({_n: getattr(_cov14_ops, _n) for _n in _cov14_ops.__all__})
__all__ += [_n for _n in _cov14_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov14_ops.MEL_PROCS

# parity round 13a: Display > Hide / Show by type, plane, Select Next / Previous Key, more Heads Up Display toggles,
# Hide Intermediate Objects on the deformed object, clip -paste after a named copy (cmds_r13a_ops.py)
from . import cmds_r13a_ops as _r13a_ops  # noqa: E402
_r13a_ops._extend_shim()
globals().update({_n: getattr(_r13a_ops, _n) for _n in _r13a_ops.__all__})
__all__ += [_n for _n in _r13a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r13a_ops.MEL_PROCS

# parity round 13b: move -os, duplicate -renameChildren, shape attributes, layer member order, particleCloud1, cutKey
# tangents, blendShape export / import / delete (cmds_r13b_ops.py)
from . import cmds_r13b_ops as _r13b_ops  # noqa: E402
_r13b_ops._extend_shim()
globals().update({_n: getattr(_r13b_ops, _n) for _n in _r13b_ops.__all__})
__all__ += [_n for _n in _r13b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r13b_ops.MEL_PROCS

# parity coverage batch 15: Toon fill shaders, To Face Path, Cluster Curve, fluid containers, Remove nCloth,
# rigid body collision, asset anchors / connections, Delete All Bookmarks (cmds_cov15_ops.py)
from . import cmds_cov15_ops as _cov15_ops  # noqa: E402
_cov15_ops._extend_shim()
globals().update({_n: getattr(_cov15_ops, _n) for _n in _cov15_ops.__all__})
__all__ += [_n for _n in _cov15_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov15_ops.MEL_PROCS

# parity round 14a: Nucleus - nCloth input shape / display / rest / output space, nConstraints, Evaluate Nodes,
# Hide / Show dynamics, Volume Curve, Connect to Time, Barrier Constraint, Goal, Springs, emitters (cmds_r14a_ops.py)
from . import cmds_r14a_ops as _r14a_ops  # noqa: E402
_r14a_ops._extend_shim()
globals().update({_n: getattr(_r14a_ops, _n) for _n in _r14a_ops.__all__})
__all__ += [_n for _n in _r14a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r14a_ops.MEL_PROCS

# parity round 14c: Select > Components NURBS / vertex face masks, play and Playback > Play / Backward / Stop, Delete
# Bookmark, Hypershade delete / select by type, bake sets, image plane node, Archive Scene (cmds_r14c_ops.py)
from . import cmds_r14c_ops as _r14c_ops  # noqa: E402
_r14c_ops._extend_shim()
globals().update({_n: getattr(_r14c_ops, _n) for _n in _r14c_ops.__all__})
__all__ += [_n for _n in _r14c_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r14c_ops.MEL_PROCS

# parity round 14b: nHair (Create Hair, Delete Hair / Entire Hair System, Set Start / Rest Position, Convert
# Selection, Randomize Follicles, Smooth), fluid emitters / Make Collide / Pond, fluid textures / heightField nodes,
# Ocean, preview planes, dynamic locators, boats, wake (cmds_r14b_ops.py)
from . import cmds_r14b_ops as _r14b_ops  # noqa: E402
_r14b_ops._extend_shim()
globals().update({_n: getattr(_r14b_ops, _n) for _n in _r14b_ops.__all__})
__all__ += [_n for _n in _r14b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r14b_ops.MEL_PROCS

# parity coverage batch 16: ls -noIntermediate, Unpublish Selection Transform, Lock / Unlock Unpublished Attributes,
# lockNode of assets (cmds_cov16_ops.py)
from . import cmds_cov16_ops as _cov16_ops  # noqa: E402
_cov16_ops._extend_shim()
globals().update({_n: getattr(_cov16_ops, _n) for _n in _cov16_ops.__all__})
__all__ += [_n for _n in _cov16_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov16_ops.MEL_PROCS

# parity round 15c (surfaces / modify / deform): isoparm picks, Move Seam, Break / Smooth Tangent, NURBS masks,
# tessellation, jiggle deformer, wire holders, containerPublish (cmds_r15c_s_ops.py)
from . import cmds_r15c_s_ops as _r15c_s_ops  # noqa: E402
_r15c_s_ops._extend_shim()
globals().update({_n: getattr(_r15c_s_ops, _n) for _n in _r15c_s_ops.__all__})
__all__ += [_n for _n in _r15c_s_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15c_s_ops.MEL_PROCS

# parity round 15a: Paint Effects strokes / brushes / line modifiers / toon outlines, Display > Hide / Show > Strokes
# (cmds_r15a_ops.py)
from . import cmds_r15a_ops as _r15a_ops  # noqa: E402
_r15a_ops._extend_shim()
globals().update({_n: getattr(_r15a_ops, _n) for _n in _r15a_ops.__all__})
__all__ += [_n for _n in _r15a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15a_ops.MEL_PROCS

# nHair display / convert selection / output curves / transplant, nConstraint Replace Members (cmds_r15c_h_ops.py)
from . import cmds_r15c_h_ops as _r15c_h_ops  # noqa: E402
_r15c_h_ops._extend_shim()
globals().update({_n: getattr(_r15c_h_ops, _n) for _n in _r15c_h_ops.__all__})
__all__ += [_n for _n in _r15c_h_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15c_h_ops.MEL_PROCS

# Evaluate Nodes of other types, Playback ranges, Per Instance Sharing, Prelight, vertex-order tools, stereo camera
# sets, ghosting, Increment and Save (cmds_r15c_ops.py)
from . import cmds_r15c_ops as _r15c_ops  # noqa: E402
_r15c_ops._extend_shim()
globals().update({_n: getattr(_r15c_ops, _n) for _n in _r15c_ops.__all__})
__all__ += [_n for _n in _r15c_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15c_ops.MEL_PROCS

# Fluid contents / gradients, Make Motion Field, Dynamic Surface buoy, field ownership, initial states, New Solver,
# nParticle to Polygons, per-point emission rates, Shatter / Smoke / Delete Flow, MEL exists (cmds_r15c_d_ops.py)
from . import cmds_r15c_d_ops as _r15c_d_ops  # noqa: E402
_r15c_d_ops._extend_shim()
globals().update({_n: getattr(_r15c_d_ops, _n) for _n in _r15c_d_ops.__all__})
__all__ += [_n for _n in _r15c_d_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15c_d_ops.MEL_PROCS


# parity round 15b: Cache > Geometry Cache and nCache (cacheFile / historySwitch / cacheBlend on the kit's PC2 point
# caches), keys on deformer attributes, particle disk / memory caching (cmds_r15b_ops.py)
from . import cmds_r15b_ops as _r15b_ops  # noqa: E402
_r15b_ops._extend_shim()
globals().update({_n: getattr(_r15b_ops, _n) for _n in _r15b_ops.__all__})
__all__ += [_n for _n in _r15b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r15b_ops.MEL_PROCS


# parity round 16a: Set NURBS Tessellation time, Texture to Geometry, joints picked beside components, Interactive
# Bind Skin, Fireworks / Curve Flow rigs (cmds_r16a_ops.py)
from . import cmds_r16a_ops as _r16a_ops  # noqa: E402
_r16a_ops._extend_shim()
globals().update({_n: getattr(_r16a_ops, _n) for _n in _r16a_ops.__all__})
__all__ += [_n for _n in _r16a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r16a_ops.MEL_PROCS

# parity coverage batch 17: nCloth / nComponent texture and per-vertex maps, Convert Texture to Vertex Map, Tearable
# Surface attributes, PSD networks, reference proxies (cmds_cov17_ops.py)
from . import cmds_cov17_ops as _cov17_ops  # noqa: E402
_cov17_ops._extend_shim()
globals().update({_n: getattr(_cov17_ops, _n) for _n in _cov17_ops.__all__})
__all__ += [_n for _n in _cov17_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov17_ops.MEL_PROCS

# parity coverage batch 18: Graph Editor / Dope Sheet ripple delete, redundant keys, offset keys; Trax split, merge,
# cut / copy / paste, trim, activate keys, time warp, merge cache clips (cmds_cov18_ops.py)
from . import cmds_cov18_ops as _cov18_ops  # noqa: E402
_cov18_ops._extend_shim()
globals().update({_n: getattr(_cov18_ops, _n) for _n in _cov18_ops.__all__})
__all__ += [_n for _n in _cov18_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov18_ops.MEL_PROCS

# parity round 18a: Shape Editor groups (targetDirectory), Buffer Curve > Reference, Trax Copy Channel Offsets /
# Group / Ungroup (cmds_r18a_ops.py)
from . import cmds_r18a_ops as _r18a_ops  # noqa: E402
_r18a_ops._extend_shim()
globals().update({_n: getattr(_r18a_ops, _n) for _n in _r18a_ops.__all__})
__all__ += [_n for _n in _r18a_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _r18a_ops.MEL_PROCS

# parity coverage batch 19: Shape Editor Merge Targets (blendShape -mergeSource / -mergeTarget), target picks by
# plug, Add Combination Target, Deselect All (cmds_cov19_ops.py)
from . import cmds_cov19_ops as _cov19_ops  # noqa: E402
_cov19_ops._extend_shim()
globals().update({_n: getattr(_cov19_ops, _n) for _n in _cov19_ops.__all__})
__all__ += [_n for _n in _cov19_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _cov19_ops.MEL_PROCS

# Trax clip weight / hold / cycles / offsets on clipSchedule, Set Clip Ghost Root (clipToGhostData), the Maya clip
# result refresh after each command (cmds_trax_ops.py, operators/trax_eval.py)
from . import cmds_trax_ops as _trax_ops  # noqa: E402
_trax_ops._extend_shim()
globals().update({_n: getattr(_trax_ops, _n) for _n in _trax_ops.__all__})
__all__ += [_n for _n in _trax_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _trax_ops.MEL_PROCS

# Mesh > Smooth Proxy as Maya builds it: a second, smoothed mesh, shape visibility, Remove Subdiv Proxy Mirror
# (cmds_trax_b_ops.py, operators/smooth_proxy.py)
from . import cmds_trax_b_ops as _trax_b_ops  # noqa: E402
_trax_b_ops._extend_shim()
globals().update({_n: getattr(_trax_b_ops, _n) for _n in _trax_b_ops.__all__})
__all__ += [_n for _n in _trax_b_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _trax_b_ops.MEL_PROCS

# separate Maya pivots (tag pivot): xform / move / rotate / scale pivot flags, getAttr / setAttr / setKeyframe of
# rotatePivot, scalePivot, their translates, rotateAxis and shear (cmds_pivot_ops.py over maya_pivots.py)
from . import cmds_pivot_ops as _pivot_ops  # noqa: E402
_pivot_ops._extend_shim()
globals().update({_n: getattr(_pivot_ops, _n) for _n in _pivot_ops.__all__})
__all__ += [_n for _n in _pivot_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _pivot_ops.MEL_PROCS


# MEL / Maya ASCII lane: ``file`` reads and writes real .ma (mel/ma_io), the MEL interpreter is mel/ (cmds_mel_ops.py)
from . import cmds_mel_ops as _mel_ops  # noqa: E402
_mel_ops._extend_shim()
globals().update({_n: getattr(_mel_ops, _n) for _n in _mel_ops.__all__})
__all__ += [_n for _n in _mel_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _mel_ops.MEL_PROCS

# uifix lane: timeControl sound, Set Range to Sound Length, Export Selected Network, Publish Node, Match Clips
# (cmds_uifix_ops.py)
from . import cmds_uifix_ops as _uifix_ops  # noqa: E402
_uifix_ops._extend_shim()
globals().update({_n: getattr(_uifix_ops, _n) for _n in _uifix_ops.__all__})
__all__ += [_n for _n in _uifix_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _uifix_ops.MEL_PROCS

# alayer lane: bakeResults smart / sparse / oversampling / animation-layer flags, performAnimLayerMerge
# (cmds_alayer_ops.py; replaces cmds_anim_ops.bakeResults, which it calls for the sampling)
from . import cmds_alayer_ops as _alayer_ops  # noqa: E402
globals().update({_n: getattr(_alayer_ops, _n) for _n in _alayer_ops.__all__})
__all__ += [_n for _n in _alayer_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _alayer_ops.MEL_PROCS

# mash lane: MASH networks (getAttr / setAttr / setKeyframe / connectAttr of MASH plugs, ls / nodeType / select /
# delete of MASH nodes, createMeshFromPoints, CreateMashNetwork ...; cmds_mash_ops.py over operators/mash_nodes.py)
from . import cmds_mash_ops as _mash_ops  # noqa: E402
_mash_ops._extend_shim()
globals().update({_n: getattr(_mash_ops, _n) for _n in _mash_ops.__all__})
__all__ += [_n for _n in _mash_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _mash_ops.MEL_PROCS

# groom lane: XGen Interactive Groom descriptions on hair Curves objects, their xgm* nodes and modifiers
# (cmds_groom_ops.py)
from . import cmds_groom_ops as _groom_ops  # noqa: E402
_groom_ops._extend_shim()
globals().update({_n: getattr(_groom_ops, _n) for _n in _groom_ops.__all__})
__all__ += [_n for _n in _groom_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _groom_ops.MEL_PROCS

# gaps lane: Trax Match Clips (clipMatching, clip offsetXform, select of character names) (cmds_gaps_trax_ops.py)
from . import cmds_gaps_trax_ops as _gaps_trax_ops  # noqa: E402
_gaps_trax_ops._extend_shim()
globals().update({_n: getattr(_gaps_trax_ops, _n) for _n in _gaps_trax_ops.__all__})
__all__ += [_n for _n in _gaps_trax_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _gaps_trax_ops.MEL_PROCS



# gaps lane (.ma replay flags): polyExtrudeFacet -lsx / -lsy / -lsz / -lt, move -ls on objects (cmds_gaps_ma_ops.py)
from . import cmds_gaps_ma_ops as _gaps_ma_ops  # noqa: E402
_gaps_ma_ops._extend_shim()
globals().update({_n: getattr(_gaps_ma_ops, _n) for _n in _gaps_ma_ops.__all__})
__all__ += [_n for _n in _gaps_ma_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _gaps_ma_ops.MEL_PROCS
# arnold lane: MtoA (Arnold for Maya) nodes, Arnold attributes on Maya nodes, their connections, lights and render
# settings (cmds_arnold_ops.py over arnold_data.py; Blender side operators/arnold_build.py; ``mtoa`` package
# mtoa_api.py)
from . import cmds_arnold_ops as _arnold_ops  # noqa: E402
_arnold_ops._extend_shim()
globals().update({_n: getattr(_arnold_ops, _n) for _n in _arnold_ops.__all__})
__all__ += [_n for _n in _arnold_ops.__all__ if _n not in __all__]


def _guarded(fn):
    """Run a command in the script's window when a ``cmds.file`` load left the context without one."""
    @functools.wraps(fn)
    def command(*args, **kwargs):
        from .cmds_file import script_window
        from . import cmds_rig

        def run():
            r = cmds_rig.intercept(fn.__name__, fn, args, kwargs)
            return fn(*args, **kwargs) if r is cmds_rig.PASS else r
        win = script_window()
        _DEPTH[0] += 1
        try:
            if win is None:
                result = run()
            else:
                with bpy.context.temp_override(window=win, screen=win.screen):
                    result = run()
        finally:
            _DEPTH[0] -= 1
        if not _DEPTH[0]:
            for hook in AFTER_COMMAND:
                hook(fn.__name__, kwargs)
        return result
    return command


for _name in __all__:
    globals()[_name] = _guarded(globals()[_name])
del _name
# uirest lane d: tool context commands (manipMoveContext, jointCtx, sculptMeshCacheCtx, ...) and contextInfo, bound
# to the kit tools' Tool Settings (cmds_uirest_ops.py, ui/tool_settings_uirest.py)
from . import cmds_uirest_ops as _uirest_ops  # noqa: E402
globals().update({_n: _guarded(getattr(_uirest_ops, _n)) for _n in _uirest_ops.__all__})
__all__ += [_n for _n in _uirest_ops.__all__ if _n not in __all__]
MEL_PROCS = MEL_PROCS + _uirest_ops.MEL_PROCS
