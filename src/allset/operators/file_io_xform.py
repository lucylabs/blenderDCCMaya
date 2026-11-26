# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's transform channels on imported objects (Y-up display): rotate order, pivots, keys and tangents.

Blender's FBX / Alembic readers only give each object a matrix (decomposed in rotate order XYZ, pivots folded into
translate) and, for FBX, keys sampled per frame. Maya reads the channels themselves: translate / rotate / scale,
rotateOrder, rotatePivot / scalePivot and their translates, and the animation curves with their tangents. Here the
file's own values (``Node``, filled by the format readers ``fbx_nodes`` / file_io_abc) go back onto the kit
objects, the Y-up display's way (axis_display: Maya xyz = Blender 'XZY', translate (x, y, z) = Blender (x, -z, y)):

- channels: the Channel Box reads the file's numbers; cameras and directional / spot / area lights keep the kit's
  level rest turn (``axis_display.rest_offset``, operators/create LEVEL);
- pivots: the kit has one pivot, the object origin plus ``delta_location`` (operators/pivot). Maya's local matrix
  T . Rt . Rp . R . Rp^-1 . St . Sp . S . Sp^-1 is rewritten exactly as T(dl + t) . R . S . T(-pv): dl = Rp + Rt,
  pv = Sp - S^-1 (Sp + St - Rp) (= the rotate pivot when both pivots are the same point, Maya's usual case). The
  geometry moves by -pv so world positions stay; children get the parent inverse T(-pv) (operators/freeze
  ``shift_pivot`` rule). Limits: a scale pivot apart from the rotate pivot is folded into the one pivot (xform -q -sp
  reads the rotate pivot); animated pivots keep their first value;
- rotateAxis / FBX Pre- / PostRotation on a transform (not cameras / lights, whose PostRotation is FBX's own axis
  convention): folded into rotate (the kit has no rotateAxis), keyed per frame when animated;
- keys: one F-curve per keyed channel with the file's keys and tangents (fbx_rig_import ``fill_fcurve``: Maya auto,
  spline / flat / fixed slopes, weights, linear, stepped); channels Maya would have to resample (rotateAxis, a level
  camera in an order not starting with X) are keyed on every frame of their keyed range.

Only with the Y-up display (``axis_display.on()``); Up Axis Z keeps the readers' result and ``bake_conversion``.
Every object's world matrix and world geometry are kept: the data takes W_new^-1 . W_old.
"""

import math

import bpy
from mathutils import Euler, Matrix, Vector

from .. import axis_display

C = Matrix.Rotation(math.pi / 2.0, 4, 'X')        # blender = C @ maya
C3 = C.to_3x3()
C3_INV = C3.transposed()
_PATHS = ("location", "rotation_euler", "rotation_quaternion", "rotation_axis_angle", "scale")


class Node:
    """A Maya transform's channels as the file holds them (Maya axes, file units, degrees)."""

    def __init__(self, name, kind="transform"):
        self.name, self.kind = name, kind        # kind: transform / mesh / camera / light / locator
        self.t, self.r, self.s = Vector((0.0, 0.0, 0.0)), Vector((0.0, 0.0, 0.0)), Vector((1.0, 1.0, 1.0))
        self.ro = "xyz"
        self.rp, self.rpt = Vector((0.0, 0.0, 0.0)), Vector((0.0, 0.0, 0.0))
        self.sp, self.spt = Vector((0.0, 0.0, 0.0)), Vector((0.0, 0.0, 0.0))
        self.sh = Vector((0.0, 0.0, 0.0))         # Maya shear xy, xz, yz (Alembic's mayaShear op)
        self.pre = None                           # 3x3 rotations (Maya axes) around rotate: pre @ R @ post
        self.post = None
        self.keys = {}                            # "t0" .. "s2" -> fbx_rig_import.curve_keys lists

    def rotation(self, r):
        m = Euler([math.radians(a) for a in r], self.ro.upper()).to_matrix()
        if self.pre is not None:
            m = self.pre @ m
        if self.post is not None:
            m = m @ self.post
        return m


def _rest_offset(ob):
    fn = getattr(axis_display, "rest_offset", None)
    return fn(ob) if fn is not None else 0.0


def _stored(eul, mode, off, compat=None):
    fn = getattr(axis_display, "stored_rotation", None)
    if fn is None or not off:
        return list(eul)
    return fn(eul, mode, off, compat)


def _b(v, unit=1.0):
    return Vector(axis_display.from_maya([x * unit for x in v]))


def parts(node, ob, unit, t=None, r=None, s=None, compat=None):
    """Blender channels for the node's values (or the given t / r / s): (mode, location, euler, scale, dl, pv)."""
    t = node.t if t is None else t
    r = node.r if r is None else r
    s = node.s if s is None else s
    mode = axis_display.blender_order(node.ro)
    off = _rest_offset(ob)
    if node.pre is None and node.post is None:
        eul = _stored(axis_display.from_maya([math.radians(a) for a in r], "ROT"), mode, off, compat)
    else:
        m = C3 @ node.rotation(r) @ C3_INV
        if off:
            m = m @ Matrix.Rotation(off, 3, 'X')
        eul = list(m.to_euler(mode, Euler(compat, mode)) if compat is not None else m.to_euler(mode))
    scale = Vector(axis_display.from_maya(s, "SCALE"))
    rp, rpt, sp, spt = (_b(v, unit) for v in (node.rp, node.rpt, node.sp, node.spt))
    dl = rp + rpt
    if any(abs(x) < 1e-12 for x in scale):
        pv = rp
    else:
        q = sp + spt - rp
        pv = sp - Vector((q.x / scale.x, q.y / scale.y, q.z / scale.z))
    return mode, _b(t, unit), Vector(eul), scale, dl, pv


def _values_now(node, scene):
    """(t, r, s) of the node at the scene's current frame (its keys evaluated), so the data offset is computed
    where the reader left the object."""
    if not node.keys:
        return node.t, node.r, node.s
    from .fbx_rig_import import Scratch
    f = scene.frame_current
    scratch = Scratch()
    try:
        out = []
        for k, d in (("t", node.t), ("r", node.r), ("s", node.s)):
            v = Vector(d)
            for i in range(3):
                keys = node.keys.get(f"{k}{i}")
                if keys:
                    scratch.add(f"{k}{i}", keys, keys[0][0])
                    v[i] = scratch.value(f"{k}{i}", f, d[i])
            out.append(v)
        return out
    finally:
        scratch.close()


def _basis(mode, loc, eul, scale, dl):
    return (Matrix.Translation(loc + dl) @ Euler(eul, mode).to_matrix().to_4x4()
            @ Matrix.Diagonal((scale.x, scale.y, scale.z, 1.0)))


def _parents_first(obs):
    rank = {}

    def depth(ob):
        if ob not in rank:
            rank[ob] = 0 if ob.parent is None else depth(ob.parent) + 1
        return rank[ob]
    return sorted(obs, key=depth)


def _bakeable_data(ob):
    if ob.type not in ('MESH', 'CURVE') or ob.data is None or ob.data.users != 1:
        return False
    if any(m.type in ('MESH_SEQUENCE_CACHE', 'ARMATURE') for m in ob.modifiers):
        return False
    return "transform" in ob.data.bl_rna.functions


def _identity(m, eps=1e-6):
    return all(abs(m[i][j] - (1.0 if i == j else 0.0)) < eps for i in range(4) for j in range(4))


def apply(context, pairs, unit):
    """Give each (object, Node) of ``pairs`` the node's Maya channels, pivots and keys (module docstring);
    ``unit`` = BU per file unit. Returns the set of objects done (none with Up Axis Z)."""
    if not axis_display.on() or not pairs:
        return set()
    from ..command_line.cmds_shim import PIVOT_PROP
    nodes = dict(pairs)
    scene = context.scene
    scene.frame_set(scene.frame_current)          # the readers' keys / caches at the current frame
    w_old = {ob: ob.matrix_world.copy() for ob in nodes}
    w_new, pv_of, off_of = {}, {}, {}
    done = set()
    for ob in _parents_first(nodes):
        node = nodes[ob]
        if ob.parent is not None and ob.parent_type != 'OBJECT':
            continue
        mode, loc, eul, scale, dl, pv = parts(node, ob, unit, *_values_now(node, scene))
        eps = 1e-5 * max(1.0, loc.length)          # float noise in a file's pivots is no pivot
        if pv.length < eps and dl.length < eps:
            pv, dl = Vector((0.0, 0.0, 0.0)), Vector((0.0, 0.0, 0.0))
        if (pv.length > 0.0 or dl.length > 0.0) and ob.type != 'EMPTY' and not _bakeable_data(ob):
            continue                 # a pivot needs the data moved (shared / cached / skinned data: reader's result)
        off = _rest_offset(ob)
        par = ob.parent
        if par in w_new:
            pinv = Matrix.Translation(-pv_of[par])
            if off_of[par]:
                pinv = Matrix.Rotation(-off_of[par], 4, 'X') @ pinv
            pw = w_new[par]
        else:
            pinv = Matrix.Identity(4)
            pw = par.matrix_world.copy() if par is not None else Matrix.Identity(4)
        _clear_transform_curves(ob)
        ob.matrix_parent_inverse = pinv
        ob.rotation_mode = mode
        ob.location, ob.rotation_euler, ob.scale = loc, eul, scale
        ob.delta_location = dl
        ob.delta_rotation_euler = (0.0, 0.0, 0.0)
        ob.delta_scale = (1.0, 1.0, 1.0)
        if pv.length > 0.0:
            ob[PIVOT_PROP] = [*pv, *dl]
        elif PIVOT_PROP in ob:
            del ob[PIVOT_PROP]
        basis = _basis(mode, loc, eul, scale, dl)
        w_new[ob] = pw @ pinv @ basis
        pv_of[ob], off_of[ob] = pv, off
        d = w_new[ob].inverted_safe() @ w_old[ob]
        if node.sh.length > 1e-9 and _bakeable_data(ob):
            # a sheared Maya transform: the reader's matrix lost the shear, its data is the file's object space;
            # keep that (only the one-pivot shift) and let _separate_pivots give the transform its shear back
            d = Matrix.Translation(-pv)
        if not _identity(d):
            if _bakeable_data(ob):
                if isinstance(ob.data, bpy.types.Mesh):
                    ob.data.transform(d, shape_keys=True)
                else:
                    ob.data.transform(d)
            elif ob.type == 'EMPTY':
                ob.empty_display_size *= sum(d.to_scale()) / 3.0
        done.add(ob)
    for ob in done:
        if nodes[ob].keys:
            _key(context, ob, nodes[ob], unit)
    context.view_layer.update()
    _separate_pivots(context, nodes, done, unit)
    return done


def _separate_pivots(context, nodes, done, unit):
    """The file's four pivot vectors as Maya's separate pivots (maya_pivots) where the one-pivot rewrite above folded
    them (scale pivot apart from the rotate pivot, or a scale pivot translate): same world matrix, ``xform -q -sp``
    now reads the file's scale pivot (Maya's FBX RotationPivot / RotationOffset / ScalingPivot / ScalingOffset,
    Alembic's pivot ops; parity 3307)."""
    from .. import maya_pivots
    for ob in _parents_first(done):
        node = nodes[ob]
        if node.pre is not None or node.post is not None or not _bakeable_data(ob):
            continue
        sheared = node.sh.length > 1e-9
        if (node.sp - node.rp).length < 1e-9 and node.spt.length < 1e-9 and not sheared:
            continue
        vals = dict(rotatePivot=tuple(x * unit for x in node.rp), scalePivot=tuple(x * unit for x in node.sp),
                    rotatePivotTranslate=tuple(x * unit for x in node.rpt),
                    scalePivotTranslate=tuple(x * unit for x in node.spt))
        if sheared:     # the readers drop it (Blender channels hold none); the data is in the file's object space
            vals["shear"] = tuple(node.sh)
        maya_pivots.set(ob, preserve=False, **vals)
    context.view_layer.update()


# --- keys -----------------------------------------------------------------------------------------------------------

def _clear_transform_curves(ob):
    from .. import compat
    coll = compat.id_fcurve_collection(ob)
    if coll is None:
        return
    for fc in [c for c in coll if c.data_path in _PATHS]:
        coll.remove(fc)


def _fcurve(ob, path, index):
    from .. import compat
    coll = compat.id_fcurve_collection(ob)
    fc = coll.find(path, index=index) if coll is not None else None
    if fc is None:
        ob.keyframe_insert(path, index=index, group="Object Transforms")
        fc = next(c for c in compat.id_fcurves(ob) if c.data_path == path and c.array_index == index)
    return fc


def _key(context, ob, node, unit):
    from .fbx_rig_import import Scratch, fill_fcurve
    mode = axis_display.blender_order(node.ro)
    off = _rest_offset(ob)
    exact_r = node.pre is None and node.post is None and (not off or mode[0] == 'X')
    for i in range(3):
        keys = node.keys.get(f"t{i}")
        if keys:
            bi, sign = axis_display.channel_map("LOC", i)
            fill_fcurve(_fcurve(ob, "location", bi), keys, a=sign * unit)
        keys = node.keys.get(f"s{i}")
        if keys:
            bi, _sign = axis_display.channel_map("SCALE", i)
            fill_fcurve(_fcurve(ob, "scale", bi), keys)
        keys = node.keys.get(f"r{i}")
        if keys and exact_r:
            bi, sign = axis_display.channel_map("ROT", i)
            fill_fcurve(_fcurve(ob, "rotation_euler", bi), keys, a=sign * math.pi / 180.0,
                        b=off if bi == 0 else 0.0)
    rkeys = [node.keys[f"r{i}"] for i in range(3) if node.keys.get(f"r{i}")]
    if exact_r or not rkeys:
        return
    # rotateAxis / a level camera in another order: the rotation keyed on every frame of its range
    scratch = Scratch()
    try:
        for i in range(3):
            if node.keys.get(f"r{i}"):
                scratch.add(f"r{i}", node.keys[f"r{i}"], rkeys[0][0][0])
        a = min(ks[0][0] for ks in rkeys)
        b = max(ks[-1][0] for ks in rkeys)
        frames = list(range(math.floor(a + 1e-6), math.ceil(b - 1e-6) + 1))
        prev = None
        vals = []
        for f in frames:
            r = Vector([scratch.value(f"r{i}", f, node.r[i]) for i in range(3)])
            eul = parts(node, ob, unit, r=r, compat=prev)[2]
            vals.append(eul)
            prev = eul
        for j in range(3):
            fc = _fcurve(ob, "rotation_euler", j)
            kp = fc.keyframe_points
            kp.clear()
            kp.add(len(frames))
            for k, f in enumerate(frames):
                kp[k].co = (f, vals[k][j])
                kp[k].interpolation = 'LINEAR'
            fc.update()
    finally:
        scratch.close()


# --- FBX ------------------------------------------------------------------------------------------------------------

_FBX_KIND = {b"Mesh": "mesh", b"Null": "transform", b"Camera": "camera", b"Light": "light",
             b"NurbsCurve": "transform", b"Nurb": "transform", b"NurbsSurface": "transform"}


def _p70_values(model):
    from . import fbx_rig
    out = {}
    for p in fbx_rig._p70(model).elems:
        if p.props and len(p.props) > 4:
            out[p.props[0]] = p.props[4:]
    return out


def fbx_node(index, uid, fps):
    """Node of FBX model ``uid`` (its Lcl values, RotationOrder, pivots, Pre / PostRotation and curves)."""
    from . import fbx_rig, fbx_rig_import
    m = index.models[uid]
    kind = _FBX_KIND.get(m.props[2], "transform")
    node = Node(fbx_rig.name_of(m), kind)
    p = _p70_values(m)

    def vec(name, default=(0.0, 0.0, 0.0)):
        v = p.get(name)
        return Vector([float(x) for x in v[:3]]) if v is not None and len(v) >= 3 else Vector(default)
    node.t, node.r, node.s = vec(b"Lcl Translation"), vec(b"Lcl Rotation"), vec(b"Lcl Scaling", (1.0, 1.0, 1.0))
    order = int(p.get(b"RotationOrder", [0])[0])
    node.ro = fbx_rig_import._ORDERS.get(order, "XYZ").lower()
    node.rp, node.rpt = vec(b"RotationPivot"), vec(b"RotationOffset")
    node.sp, node.spt = vec(b"ScalingPivot"), vec(b"ScalingOffset")
    if int(p.get(b"RotationActive", [0])[0]):
        pre, post = vec(b"PreRotation"), vec(b"PostRotation")
        if pre.length > 1e-9:
            node.pre = Euler([math.radians(a) for a in pre], 'XYZ').to_matrix()
        if post.length > 1e-9 and kind not in ("camera", "light"):     # cameras / lights: FBX's own axes
            node.post = Euler([math.radians(a) for a in post], 'XYZ').to_matrix().inverted()
    for attr, k in ((b"Lcl Translation", "t"), (b"Lcl Rotation", "r"), (b"Lcl Scaling", "s")):
        _cn, cs = index.channel(uid, attr)
        for i, c in enumerate(cs):
            if c is not None and c.first(b"KeyTime") is not None and len(c.first(b"KeyTime").props[0]):
                node.keys[f"{k}{i}"] = fbx_rig_import.curve_keys(c, fps)
    return node


def fbx_unit(tree, scene):
    """BU per FBX file unit, as Blender's reader converts it (UnitScaleFactor cm per unit)."""
    from .fbx_rig_import import _settings
    usf = float(_settings(tree).get(b"UnitScaleFactor", 1.0) or 1.0)
    us = scene.unit_settings
    sl = (us.scale_length or 1.0) if us.system != 'NONE' else 1.0
    return usf / (100.0 * sl)


def _base(name):
    head, dot, tail = name.rpartition(".")
    return head if dot and tail.isdigit() and len(tail) == 3 else name


def match_models(index, obs):
    """{object: model uid} by name down the hierarchy (Blender may add .001 to a name taken in the scene)."""
    children = {}
    for uid, m in index.models.items():
        if m.props[2] == b"LimbNode":
            continue
        children.setdefault(index.parent.get(uid, 0), []).append(uid)
    from . import fbx_rig
    names = {uid: fbx_rig.name_of(m) for uid, m in index.models.items()}
    out, used = {}, set()
    for ob in _parents_first(obs):
        pu = out.get(ob.parent, 0) if ob.parent is not None else 0
        cands = children.get(pu, []) if (ob.parent is None or ob.parent in out) else \
            [u for us_ in children.values() for u in us_]
        for want in (ob.name, _base(ob.name)):
            uid = next((u for u in cands if u not in used and names[u] == want), None)
            if uid is not None:
                out[ob] = uid
                used.add(uid)
                break
    return out


def fbx_shape_deltas(context, path, obs):
    """Blender's reader adds blend shape offsets to a mesh it baked the axis conversion into (bake_space_transform)
    without converting them ($S/addons_core/io_scene_fbx/import_fbx.py blen_read_shapes): a Maya target raised
    along Y landed on Blender -Y. Turn each shape key's offsets by the reader's conversion (Y-up file: C, x the unit
    scale it used on the mesh)."""
    from . import fbx_rig
    from .fbx_rig_import import _settings
    meshes = [o for o in obs if o.type == 'MESH' and o.data.shape_keys is not None]
    if not meshes or fbx_rig.modules() is None:
        return 0
    try:
        tree, _version = fbx_rig.load(path)
    except Exception:
        return 0
    s = _settings(tree)
    up, sign = int(s.get(b"UpAxis", 1)), int(s.get(b"UpAxisSign", 1))
    if up == 2 and sign == 1:
        return 0                     # Z up: no turn
    if up != 1 or sign != 1:
        return 0                     # (only Maya's Y up is handled)
    g = C3 * fbx_unit(tree, context.scene)
    done = 0
    for me in {o.data for o in meshes}:
        keys = me.shape_keys.key_blocks
        for kb in list(keys)[1:]:
            ref = kb.relative_key if kb.relative_key is not None else keys[0]
            if ref == kb:
                continue
            for p, r in zip(kb.data, ref.data):
                p.co = r.co + g @ (p.co - r.co)
            done += 1
        me.update()
    return done


def fbx_apply(context, path, obs):
    """Maya channels from the FBX file on the imported objects ``obs`` (Y-up display); the objects done."""
    if not axis_display.on():
        return set()
    from . import fbx_rig, fbx_rig_import
    if fbx_rig.modules() is None:
        return set()
    try:
        tree, _version = fbx_rig.load(path)
    except Exception:            # not a binary FBX Blender's parser reads
        return set()
    index = fbx_rig.Index(tree)
    scene = context.scene
    fps = fbx_rig_import.file_fps(tree, scene)
    uids = match_models(index, obs)
    pairs = [(ob, fbx_node(index, uid, fps)) for ob, uid in uids.items()]
    done = apply(context, pairs, fbx_unit(tree, scene))
    for ob, uid in uids.items():
        if ob in done:
            fbx_shape(ob, index, uid)
    return done


# --- FBX shape attributes Blender's reader leaves out -----------------------------------------------------------------

# FBX GateFit (none, vertical, horizontal, fill, overscan, stretch) -> Maya filmFit name (operators/film_fit)
_GATE_FIT = {0: 'FILL', 1: 'VERTICAL', 2: 'HORIZONTAL', 3: 'FILL', 4: 'OVERSCAN', 5: 'FILL'}


def _attribute(index, uid):
    for c in index.conns.elems:
        if c.props[0] == b"OO" and c.props[2] == uid:
            e = next((a for a in index.objects.find(b"NodeAttribute") if a.props[0] == c.props[1]), None)
            if e is not None:
                return e
    return None


def maya_camera_defaults(cam, k, fit='HORIZONTAL', fstop=True):
    """Maya's values for what a camera file leaves out: F Stop 5.6, Orthographic Width 10, the gate fit."""
    from . import film_fit
    if fstop:
        cam.dof.aperture_fstop = 5.6
    cam.ortho_scale = 10.0 * k
    try:
        film_fit.set_fit(cam, fit)
    except Exception:         # an unknown fit name in an older film_fit
        pass


def fbx_shape(ob, index, uid):
    """Shape attributes the reader leaves out or reads differently from Maya: a locator (FBX Null whose attribute
    has a Look other than None; Maya writes Look 0 for a group) becomes a kit locator; camera F Stop, Orthographic
    Width and gate fit. (Lights: Maya decayRate has no kit attribute yet.)"""
    if ob.type == 'EMPTY' and index.models[uid].props[2] == b"Null":
        attr = _attribute(index, uid)
        if attr is not None and int(_p70_values(attr).get(b"Look", [1])[0]) != 0:
            from . import create, units
            ob[create.LOCATOR_PROP] = True
            ob.empty_display_type = 'PLAIN_AXES'
            ob.empty_display_size = units.maya_unit()
    elif ob.type == 'CAMERA':
        from . import units
        attr = _attribute(index, uid)
        p = _p70_values(attr) if attr is not None else {}
        fit = _GATE_FIT.get(int(p.get(b"GateFit", [2])[0]), 'HORIZONTAL')
        maya_camera_defaults(ob.data, units.maya_unit(), fit)


# --- Alembic ----------------------------------------------------------------------------------------------------------

def _abc_node(info, frame):
    """Node of an Alembic Xform (file_io_abc.xforms): the sample at ``frame`` as values, every varying channel as
    linear keys at the samples (Maya's cache plays the samples)."""
    samples = info["samples"]
    node = Node(info["name"])
    now = min(samples, key=lambda s: abs((s[0] if s[0] is not None else frame) - frame))[1]
    node.t, node.r, node.s = Vector(now["t"]), Vector(now["r"]), Vector(now["s"])
    node.ro = samples[0][1]["ro"]
    node.rp, node.rpt, node.sp, node.spt = (Vector(now[k]) for k in ("rp", "rpt", "sp", "spt"))
    node.sh = Vector(now.get("sh", (0.0, 0.0, 0.0)))
    if now["ra"] is not None:
        node.post = now["ra"]
    if len(samples) > 1 and all(s[0] is not None for s in samples):
        for k in "trs":
            for i in range(3):
                vals = [s[1][k][i] for s in samples]
                if max(vals) - min(vals) > 1e-12:
                    node.keys[f"{k}{i}"] = [[f, v, 'LINEAR', None, None, None, None]
                                            for (f, _c), v in zip(samples, vals)]
    return node


def abc_apply(context, path, obs, unit):
    """Maya channels from the Alembic file's xform ops on the imported objects ``obs`` (Y-up display). Maya
    locators (an Xform shape with Maya's ``locator`` property, which Blender reads as a child Empty) become kit
    locators: the child goes. Returns (objects done, objects removed)."""
    if not axis_display.on():
        return set(), []
    from . import file_io_abc
    scene = context.scene
    fps = scene.render.fps / (scene.render.fps_base or 1.0)
    info = file_io_abc.xforms(path, fps)
    if not info:
        return set(), []
    kids = {}
    for p, i in info.items():
        kids.setdefault(i["parent"], []).append(p)
    match, used = {}, set()
    for ob in _parents_first(obs):
        if ob.parent is not None and ob.parent not in match:
            continue
        parent_path = match.get(ob.parent, "") if ob.parent is not None else ""
        for want in (ob.name, _base(ob.name)):
            p = next((q for q in kids.get(parent_path, []) if q not in used and info[q]["name"] == want), None)
            if p is not None:
                match[ob] = p
                used.add(p)
                break
    removed = []
    from . import create
    for ob, p in list(match.items()):
        loc = info[p]["locator"]
        if loc is None or ob.type != 'EMPTY' or ob.children or ob.parent is None or ob.parent.type != 'EMPTY':
            continue
        par = ob.parent
        par[create.LOCATOR_PROP] = True
        par.empty_display_type = 'PLAIN_AXES'
        par.empty_display_size = loc[1][0] * unit
        del match[ob]
        removed.append(ob)
    for ob in removed:
        bpy.data.objects.remove(ob)
    frame = scene.frame_current
    # a camera whose Xform is one matrix (a Blender-written file: Maya's axes already, parity 2062): the reader still
    # turns it a quarter about its local X (its correction for the camera axes); take that back (unanimated cameras)
    for ob, p in match.items():
        if ob.type == 'CAMERA' and info[p]["samples"] is None and ob.animation_data is None and \
                not any(c.type == 'TRANSFORM_CACHE' for c in ob.constraints):
            ob.matrix_basis = ob.matrix_basis @ Matrix.Rotation(math.radians(-90.0), 4, 'X')
            from . import units
            maya_camera_defaults(ob.data, units.maya_unit(), fstop=False)     # the file's F Stop stays
    pairs = [(ob, _abc_node(info[p], frame)) for ob, p in match.items() if info[p]["samples"]]
    done = apply(context, pairs, unit)
    for ob in done:
        if ob.type == 'CAMERA':
            from . import units
            maya_camera_defaults(ob.data, units.maya_unit(), fstop=False)     # the file's F Stop stays
    return done, removed
