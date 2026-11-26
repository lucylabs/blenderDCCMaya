# SPDX-License-Identifier: GPL-3.0-or-later
"""Kit FBX export: Maya's transform channels, pivots, node kinds and curves in the file (Y-up display).

Blender's FBX writer (with the kit's Maya preset) writes every object's matrix decomposed in rotate order XYZ, the
pivot (the kit's origin + ``delta_location``) folded into translate, every empty as a locator-looking Null, cameras
and lights with their axis correction folded into Lcl Rotation, and a key on every frame of the scene range for every
object. Maya reads the file's channels as they are. ``rewrite`` (after the writer, before the Maya-safe names) puts
the kit's own Channel Box values there, the way Maya's exporter writes them:

- Lcl Translation / Rotation / Scaling = translate / rotate / scale, RotationOrder = the rotate order, RotationPivot
  = ScalingPivot = the kit's pivot (object space), RotationOffset = the rest of the pivot offset; mesh points move
  by the pivot (Maya's object space) — world positions don't change (file_io_xform docstring: the same rule read
  back);
- cameras / spot / directional / area lights: Maya's rotate plus PostRotation (0, -90, 0) / (-90, 0, 0), like
  Maya's exporter; camera InterestPosition at the centre of interest; lights DecayType 0 (Maya's No Decay: the kit
  has no Decay Rate);
- empties that are not locators: NodeAttribute Look 0 (Maya reads a Null with a Look as a locator);
- joints: NodeAttribute Size = radius x 100 / 3 (what Maya writes for its radius);
- animation: a curve per channel with the kit's own keys and tangents (no bake on every frame): Bezier keys with
  auto-clamped handles = Maya auto (flags as Maya writes them: auto, time independent, clamp progressive; the plain
  auto flag reads back as a spline), others user tangents with their slopes (broken when the two sides differ) and weights
  when a handle is not 1/3 of its span; linear / constant kept. Objects without keys get no curves. Objects whose
  channels can't be copied 1:1 (quaternion / axis-angle, constraints, drivers, a level camera in a rotate order
  not starting with X) keep the writer's bake.

Up Axis Z (``axis_display.on()`` False) leaves the writer's file as it is.
"""

import array
import math
import struct

import bpy
from mathutils import Matrix, Vector

from .. import axis_display
from . import fbx_rig

KTIME = 46186158000
_CONSTANT, _LINEAR, _CUBIC = 0x02, 0x04, 0x08
_AUTO, _USER, _BREAK = 0x100, 0x400, 0x800
_TIME_INDEPENDENT, _CLAMP_PROGRESSIVE = 0x2000, 0x4000     # with _AUTO: what Maya writes for its auto tangent
_WEIGHTED_RIGHT, _WEIGHTED_NEXT_LEFT = 0x01000000, 0x02000000
_FBX_ORDER = {"xyz": 0, "xzy": 1, "yzx": 2, "yxz": 3, "zxy": 4, "zyx": 5}
_POST = {'CAMERA': (0.0, -90.0, 0.0), 'LIGHT': (-90.0, 0.0, 0.0)}
_AUTO_HANDLES = {'AUTO_CLAMPED'}         # Maya auto (eases into extremes); Blender's unclamped auto: user slopes
_DEFAULT_WEIGHTS = struct.unpack("<f", struct.pack("<I", 3333 | (3333 << 16)))[0]    # 1/3, 1/3 (Maya writes it)


def _rest_offset(ob):
    fn = getattr(axis_display, "rest_offset", None)
    return fn(ob) if fn is not None else 0.0


def _shown(eul, mode, off):
    fn = getattr(axis_display, "shown_rotation", None)
    return list(eul) if fn is None or not off else fn(eul, mode, off)


def channels(ob, f):
    """Maya channels of kit object ``ob`` (Maya axes, file units via ``f`` = file units per BU, degrees): dict t r
    s ro rp rpt, or None (not an Euler node)."""
    from ..command_line import cmds_shim as shim
    if ob.rotation_mode not in axis_display.ORDER_B2M:
        return None
    mode = ob.rotation_mode
    off = _rest_offset(ob)
    ro = axis_display.maya_order(mode)
    r = [math.degrees(a) for a in axis_display.to_maya(_shown(ob.rotation_euler, mode, off), "ROT")]
    pv = Vector(shim.pivot_vector(ob))
    dl = Vector(ob.delta_location)
    # the local matrix against the parent's Maya world (an odd parent inverse included)
    par_w = shim.maya_world(ob.parent) if ob.parent is not None and ob.parent_type == 'OBJECT' else Matrix.Identity(4)
    local = par_w.inverted_safe() @ shim.maya_world(ob) @ Matrix.Translation(pv)
    loc = Vector(ob.location)
    rpt = local.translation - loc - pv
    out = {"t": [x * f for x in axis_display.to_maya(loc)], "r": r,
           "s": list(axis_display.to_maya(ob.scale, "SCALE")), "ro": ro,
           "rp": [x * f for x in axis_display.to_maya(pv)], "rpt": [x * f for x in axis_display.to_maya(rpt)],
           "dl": dl, "off": off}
    from .. import maya_pivots as mp
    if mp.has_model(ob):
        # separate pivots (maya_pivots): Maya's four pivot vectors, as Maya's exporter writes them (RotationPivot /
        # RotationOffset / ScalingPivot / ScalingOffset; shear and rotateAxis are not FBX transform values)
        out.update(model=True, **{k: [x * f for x in mp.get(ob, a)] for k, a in (
            ("rp", "rotatePivot"), ("sp", "scalePivot"), ("rpt", "rotatePivotTranslate"),
            ("spt", "scalePivotTranslate"))})
    return out


def _model_points(ob, pts, f):
    """File points of a pivot-model mesh in Maya's object space (maya_pivots G^-1 of the Blender data), file axes
    and units."""
    from .. import maya_pivots as mp
    c = mp._C()
    gi = mp._g(ob).inverted_safe()
    a = c.transposed() @ gi.to_3x3() @ c
    t = (c.transposed() @ gi.translation) * f
    out = array.array('d', pts)
    for i in range(0, len(pts) - 2, 3):
        q = a @ Vector((pts[i], pts[i + 1], pts[i + 2])) + t
        out[i], out[i + 1], out[i + 2] = q
    return out


def _set(model, name, vals, kind=b"Vector3D", sub=b"Vector", flag=b""):
    fbx_rig.set_vec(model, name, vals, kind, sub, flag)


def _attribute(index, uid, objects):
    for c in index.conns.elems:
        if c.props[0] == b"OO" and c.props[2] == uid:
            e = objects.get(c.props[1])
            if e is not None and e.id == b"NodeAttribute":
                return e
    return None


def _geometry(index, uid, objects):
    for c in index.conns.elems:
        if c.props[0] == b"OO" and c.props[2] == uid:
            e = objects.get(c.props[1])
            if e is not None and e.id == b"Geometry":
                return e
    return None


def _set_prop(elem, name, kind, sub, flag, value, typ):
    p70 = fbx_rig._p70(elem)
    for p in p70.elems:
        if p.props and p.props[0] == name:
            p.props = [name, kind, sub, flag, value]
            p.types = bytearray(b"SSSS" + typ)
            return
    p70.elems.append(fbx_rig.Elem(b"P", [name, kind, sub, flag, value], b"SSSS" + typ))


def _drop_prop(elem, name):
    p70 = elem.first(b"Properties70")
    if p70 is not None:
        p70.elems = [p for p in p70.elems if not (p.props and p.props[0] == name)]


# --- curves -----------------------------------------------------------------------------------------------------------

def _copyable(ob):
    """True when the kit object's animation is plain F-curves on its Euler channels (no drivers / constraints /
    NLA / delta animation)."""
    ad = ob.animation_data
    if ad is None or ad.action is None:
        return True
    if ad.drivers or ob.constraints or (ad.nla_tracks and len(ad.nla_tracks)):
        return False
    from .. import compat
    for fc in compat.id_fcurves(ob):
        if fc.data_path.startswith("delta_") or fc.data_path in ("rotation_quaternion", "rotation_axis_angle"):
            return False
    off = _rest_offset(ob)
    return not off or ob.rotation_mode[0] == 'X'


def _fcurves(ob):
    from .. import compat
    out = {}
    if ob.animation_data is None or ob.animation_data.action is None:
        return out
    for fc in compat.id_fcurves(ob):
        if fc.data_path in ("location", "rotation_euler", "scale") and len(fc.keyframe_points):
            out[(fc.data_path, fc.array_index)] = fc
    return out


def fbx_keys(fc, a, b, fps):
    """FBX key arrays (times, values, flags, data) of F-curve ``fc`` as Maya value = a * blender + b."""
    pts = list(fc.keyframe_points)
    times, vals, flags, data = [], [], [], []
    for i, p in enumerate(pts):
        f, v = p.co
        times.append(int(round(f / fps * KTIME)))
        vals.append(a * v + b)
        nxt = pts[i + 1] if i + 1 < len(pts) else None
        d = [0.0, 0.0, 0.0, 0.0]
        if p.interpolation == 'CONSTANT':
            fl = _CONSTANT
        elif p.interpolation == 'LINEAR':
            fl = _LINEAR
        elif (p.handle_right_type in _AUTO_HANDLES and (nxt is None or nxt.handle_left_type in _AUTO_HANDLES)
              and p.handle_left_type in _AUTO_HANDLES):
            fl = _CUBIC | _AUTO | _TIME_INDEPENDENT | _CLAMP_PROGRESSIVE
        else:
            fl = _CUBIC | _USER
            dx = p.handle_right[0] - f
            right = (p.handle_right[1] - v) / dx if abs(dx) > 1e-9 else 0.0
            d[0] = a * right * fps
            if nxt is not None:
                nf, nv = nxt.co
                ndx = nf - nxt.handle_left[0]
                left = (nv - nxt.handle_left[1]) / ndx if abs(ndx) > 1e-9 else 0.0
                d[1] = a * left * fps
                span = nf - f
                rw = dx / span if span > 1e-9 else 1.0 / 3.0
                lw = ndx / span if span > 1e-9 else 1.0 / 3.0
                if abs(rw - 1.0 / 3.0) > 1e-4 or abs(lw - 1.0 / 3.0) > 1e-4:
                    fl |= _WEIGHTED_RIGHT | _WEIGHTED_NEXT_LEFT
                    packed = (int(round(max(0.0, min(1.0, rw)) * 10000)) |
                              (int(round(max(0.0, min(1.0, lw)) * 10000)) << 16))
                    d[2] = struct.unpack("<f", struct.pack("<I", packed))[0]
            # broken: this key's two sides differ
            ldx = f - p.handle_left[0]
            left_here = (v - p.handle_left[1]) / ldx if abs(ldx) > 1e-9 else right
            if abs(left_here - right) > 1e-6:
                fl |= _BREAK
        if d[2] == 0.0:
            d[2] = _DEFAULT_WEIGHTS
        flags.append(fl)
        data.append(d)
    return times, vals, flags, data


def _fill_curve(curve, times, vals, flags, data):
    def put(id_, values):
        e = curve.first(id_)
        if e is not None:
            e.props[0] = array.array(e.props[0].typecode, values)     # the writer's array types (encode_bin)
    put(b"KeyTime", times)
    put(b"KeyValueFloat", vals)
    put(b"KeyAttrFlags", flags)
    put(b"KeyAttrDataFloat", [x for d in data for x in d])
    put(b"KeyAttrRefCount", [1] * len(times))
    d = curve.first(b"Default")
    if d is not None and vals:
        d.props[0] = float(vals[0])


def _remove_curves(index, tree, uid):
    """Drop the writer's curve nodes / curves of model ``uid``."""
    objects = index.objects
    nodes = {n.props[0] for (m, _attr), n in index.curve_nodes.items() if m == uid}
    for (m, _attr), ns in index.curve_nodes_all.items():
        if m == uid:
            nodes.update(n.props[0] for n in ns)
    curves = set()
    for n in nodes:
        curves.update(c.props[0] for c in index.curves.get(n, {}).values())
    gone = nodes | curves
    if not gone:
        return
    objects.elems = [e for e in objects.elems if not (e.props and e.props[0] in gone)]
    index.conns.elems = [c for c in index.conns.elems if c.props[1] not in gone and c.props[2] not in gone]


def _write_curves(index, uid, ob, ch, f, fps):
    """The kit object's own keys on the writer's curve nodes of model ``uid`` (False: nothing to write onto)."""
    fcs = _fcurves(ob)
    deg = 180.0 / math.pi
    for attr, kind, path in ((b"Lcl Translation", "LOC", "location"), (b"Lcl Rotation", "ROT", "rotation_euler"),
                             (b"Lcl Scaling", "SCALE", "scale")):
        node, cs = index.channel(uid, attr)
        if node is None:
            continue
        static = ch["t"] if kind == "LOC" else ch["r"] if kind == "ROT" else ch["s"]
        for i, curve in enumerate(cs):
            if curve is None:
                continue
            bi, sign = axis_display.channel_map(kind, i)
            fc = fcs.get((path, bi))
            if fc is None:
                t0 = curve.first(b"KeyTime")
                first = int(t0.props[0][0]) if t0 is not None and len(t0.props[0]) else 0
                _fill_curve(curve, [first], [static[i]], [_CONSTANT], [[0.0, 0.0, 0.0, 0.0]])
                continue
            if kind == "LOC":
                a, b = sign * f, 0.0
            elif kind == "ROT":
                a, b = sign * deg, (-ch["off"] * deg if bi == 0 else 0.0)
            else:
                a, b = 1.0, 0.0
            _fill_curve(curve, *fbx_keys(fc, a, b, fps))
        p70 = node.first(b"Properties70")
        if p70 is not None:
            for p in p70.elems:
                k = {b"d|X": 0, b"d|Y": 1, b"d|Z": 2}.get(p.props[0] if p.props else None)
                if k is not None:
                    p.props[4] = float(static[k])
    return True


# --- the rewrite ------------------------------------------------------------------------------------------------

def file_units_per_bu(tree, scene):
    from .fbx_rig_import import _settings
    usf = float(_settings(tree).get(b"UnitScaleFactor", 1.0) or 1.0)
    us = scene.unit_settings
    sl = (us.scale_length or 1.0) if us.system != 'NONE' else 1.0
    return 100.0 * sl / usf


def rewrite(context, path, obs):
    """Maya channels, pivots, node kinds and curves in the FBX file the writer just made (module docstring).
    ``obs`` = the exported objects. Returns the number of models changed."""
    if not axis_display.on() or fbx_rig.modules() is None:
        return 0
    from . import create
    tree, version = fbx_rig.load(path)
    index = fbx_rig.Index(tree)
    objects = {e.props[0]: e for e in index.objects.elems if e.props}
    scene = context.scene
    fps = scene.render.fps / (scene.render.fps_base or 1.0)
    f = file_units_per_bu(tree, scene)
    by_name = {}
    for uid, m in index.models.items():
        by_name.setdefault(fbx_rig.name_of(m), []).append(uid)
    context.view_layer.update()
    changed = 0
    for ob in obs:
        if ob is None or ob.type == 'ARMATURE':
            continue
        if ob.parent is not None and (ob.parent_type != 'OBJECT' or ob.parent.type == 'ARMATURE'):
            continue
        uids = [u for u in by_name.get(ob.name, []) if index.models[u].props[2] != b"LimbNode"]
        if len(uids) != 1:
            continue
        uid = uids[0]
        model = index.models[uid]
        ch = channels(ob, f)
        if ch is None:
            continue
        typ = ob.type if ob.type in _POST and ch["off"] else None
        _set(model, b"Lcl Translation", ch["t"], b"Lcl Translation", b"", b"A")
        _set(model, b"Lcl Rotation", ch["r"], b"Lcl Rotation", b"", b"A")
        _set(model, b"Lcl Scaling", ch["s"], b"Lcl Scaling", b"", b"A")
        # RotationActive: Maya (and Blender's reader) apply RotationOrder / Pre / PostRotation only with it on
        fbx_rig.set_int(model, b"RotationActive", 1, b"bool", b"")
        fbx_rig.set_int(model, b"RotationOrder", _FBX_ORDER.get(ch["ro"], 0), b"enum", b"")
        tol = 1e-5 * max(1.0, *(abs(x) for x in ch["t"]))
        if ch.get("model"):
            _set(model, b"RotationPivot", ch["rp"])
            _set(model, b"ScalingPivot", ch["sp"])
            _set(model, b"RotationOffset", ch["rpt"])
            _set(model, b"ScalingOffset", ch["spt"])
            geom = _geometry(index, uid, objects)
            if geom is not None and ob.type == 'MESH':
                v = geom.first(b"Vertices")
                if v is not None:
                    v.props[0] = _model_points(ob, v.props[0], f)
        elif any(abs(x) > tol for x in ch["rp"]) or any(abs(x) > tol for x in ch["rpt"]):
            _set(model, b"RotationPivot", ch["rp"])
            _set(model, b"ScalingPivot", ch["rp"])
            _set(model, b"RotationOffset", ch["rpt"])
            geom = _geometry(index, uid, objects)
            if geom is not None and ob.type == 'MESH':
                v = geom.first(b"Vertices")
                if v is not None:
                    pts = v.props[0]
                    rp = ch["rp"]
                    v.props[0] = array.array('d', [pts[i] + rp[i % 3] for i in range(len(pts))])
        if typ is not None:
            _set(model, b"PostRotation", _POST[typ])
        attr = _attribute(index, uid, objects)
        if attr is not None:
            if ob.type == 'EMPTY':
                if ob.get(create.LOCATOR_PROP):
                    _drop_prop(attr, b"Look")
                else:
                    _set_prop(attr, b"Look", b"enum", b"", b"", 0, b"I")
            elif ob.type == 'LIGHT':
                _set_prop(attr, b"DecayType", b"enum", b"", b"", 0, b"I")
            elif ob.type == 'CAMERA':
                _camera_attribute(attr, ob, ch, f)
                _focus_curves(index, attr, objects, ob.data)
        # curves: the kit's own keys, or none for an object without keys
        if not _fcurves(ob):
            _remove_curves(index, tree, uid)
            index = fbx_rig.Index(tree)
        elif _copyable(ob):
            _write_curves(index, uid, ob, ch, f, fps)
        changed += 1
    _joint_sizes(index, objects, obs)
    _joint_curves(index, obs, fps)
    fbx_rig.save(path, tree, version)
    return changed


def _camera_attribute(attr, ob, ch, f):
    """Maya's centre of interest (InterestPosition) and focus distance."""
    from ..command_line.cmds_shape_attrs import COI_PROP, DEFAULT_COI
    from . import units
    k = units.maya_unit()
    coi = float(ob.data.get(COI_PROP, DEFAULT_COI * k)) * f
    mw = ob.matrix_world
    look = (mw.to_3x3() @ Vector((0.0, 0.0, -1.0))).normalized()
    pos = mw.translation * f
    interest = axis_display.to_maya(pos + look * coi)
    fbx_rig.set_vec(attr, b"InterestPosition", interest, b"Vector", b"", b"A")
    _set_prop(attr, b"FocusDistance", b"Number", b"", b"A", float(ob.data.dof.focus_distance) * f, b"D")
    _drop_prop(attr, b"BackPlaneDistance")


def _focus_curves(index, attr, objects, cam):
    """Blender's writer keys FocusDistance on every camera, x 1000 (millimetres), but writes the property itself in
    scene units, so Maya re-imports focusDistance 4999.9995 for 5. Maya writes no curve for an unkeyed focus distance:
    drop it then; a keyed one is scaled to the property's unit (Maya's)."""
    uid = attr.props[0]
    nodes = {c.props[1] for c in index.conns.elems
             if c.props[0] == b"OP" and c.props[2] == uid and c.props[3] == b"FocusDistance"}
    if not nodes:
        return
    curves = {c.props[1] for c in index.conns.elems if c.props[0] == b"OP" and c.props[2] in nodes}
    from .. import compat
    keyed = any(fc.data_path == "dof.focus_distance" for fc in compat.id_fcurves(cam))
    if not keyed:
        gone = nodes | curves
        index.objects.elems = [e for e in index.objects.elems if not (e.props and e.props[0] in gone)]
        index.conns.elems = [c for c in index.conns.elems if c.props[1] not in gone and c.props[2] not in gone]
        return
    for cid in curves:
        curve = objects.get(cid)
        if curve is None or curve.id != b"AnimationCurve":
            continue
        v = curve.first(b"KeyValueFloat")
        if v is not None:
            vals = v.props[0]
            v.props[0] = array.array(getattr(vals, "typecode", "f"), [x / 1000.0 for x in vals])
        d = curve.first(b"Default")
        if d is not None and v is not None and len(v.props[0]):
            d.props[0] = float(v.props[0][0])


_BONE_PATHS = ("location", "rotation_euler", "scale")


def _bone_fcurves(arm):
    """{bone name: [F-curve]} of the armature object's own pose-bone Euler / location / scale keys."""
    from .. import compat
    out = {}
    for fc in compat.id_fcurves(arm):
        dp = fc.data_path
        if not dp.startswith('pose.bones["') or not len(fc.keyframe_points):
            continue
        name, _sep, prop = dp[len('pose.bones["'):].partition('"].')
        if prop in _BONE_PATHS:
            out.setdefault(name.replace('\\"', '"'), []).append(fc)
    return out


def _linear_fit(xs, ys):
    """(a, b) with ys = a * xs + b within float tolerance, or None."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    vx = sum((x - mx) ** 2 for x in xs)
    if vx < 1e-12:
        return None
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / vx
    b = my - a * mx
    tol = 1e-4 * max(1.0, max(abs(y) for y in ys))
    if any(abs(a * x + b - y) > tol for x, y in zip(xs, ys)):
        return None
    return a, b


def _joint_curves(index, obs, fps):
    """Joints: the writer bakes a key on every frame of the scene range for every joint channel (and
    ``fbx_rig.rewrite`` turned the bake into Maya's jointOrient / rotate values). Maya's exporter writes the joint's
    own keys: a channel whose baked values are a * (one of the bone's F-curves) + b on every frame gets that F-curve's
    keys and tangents (``fbx_keys``), a channel that never changes one key; anything else (several F-curves mixed in
    one Maya channel, constraints, drivers, NLA) keeps the bake."""
    bones = {}
    for ob in obs:
        if ob is None or ob.type != 'ARMATURE':
            continue
        ad = ob.animation_data
        if ad is not None and (ad.drivers or (ad.nla_tracks and len(ad.nla_tracks))):
            continue
        fcs = _bone_fcurves(ob)
        for pb in ob.pose.bones:
            if pb.constraints:
                continue
            bones.setdefault(pb.name, fcs.get(pb.name, []))
    if not bones:
        return 0
    n = 0
    for uid, m in index.limbs().items():
        fcs = bones.get(fbx_rig.name_of(m))
        if fcs is None:
            continue
        for attr in (b"Lcl Translation", b"Lcl Rotation", b"Lcl Scaling"):
            for node in index.curve_nodes_all.get((uid, attr), []):
                cs = index.curves.get(node.props[0], {})
                for key in (b"d|X", b"d|Y", b"d|Z"):
                    curve = cs.get(key)
                    if curve is not None and _reduce_curve(curve, fcs, fps):
                        n += 1
    return n


def _reduce_curve(curve, fcs, fps):
    t = curve.first(b"KeyTime")
    v = curve.first(b"KeyValueFloat")
    if t is None or v is None or len(t.props[0]) < 2:
        return False
    times, vals = list(t.props[0]), [float(x) for x in v.props[0]]
    if max(vals) - min(vals) <= 1e-5 * max(1.0, max(abs(x) for x in vals)):
        _fill_curve(curve, [times[0]], [vals[0]], [_CONSTANT], [[0.0, 0.0, 0.0, 0.0]])
        return True
    frames = [x / KTIME * fps for x in times]
    best = None
    for fc in fcs:
        xs = [fc.evaluate(f) for f in frames]
        fit = _linear_fit(xs, vals)
        if fit is not None:
            best = (fc, fit)
            break
    if best is None:
        return False
    fc, (a, b) = best
    _fill_curve(curve, *fbx_keys(fc, a, b, fps))
    return True


def _joint_sizes(index, objects, obs):
    """Maya joint radius in the LimbNode attribute: Size = radius x 100 / 3."""
    try:
        from ..command_line.cmds_rig_common import JOINT_RADIUS
    except ImportError:
        return
    radius = {}
    for ob in obs:
        if ob is not None and ob.type == 'ARMATURE':
            for b in ob.data.bones:
                radius.setdefault(b.name, float(b.get(JOINT_RADIUS, 1.0)))
    for uid, m in index.models.items():
        if m.props[2] != b"LimbNode":
            continue
        r = radius.get(fbx_rig.name_of(m))
        attr = _attribute(index, uid, objects)
        if r is not None and attr is not None:
            _set_prop(attr, b"Size", b"double", b"Number", b"", r * 100.0 / 3.0, b"D")
