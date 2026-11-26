# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 9 (batch-11 follow-ups, part b: Trax, time warp, Graph Editor, arcs,
playback, expressions):

- ``createNode makeThreePointCircularArc`` / ``makeTwoPointCircularArc`` (Create > Curve Tools > Three / Two Point
  Circular Arc) and ``createNode nurbsCurve``: the arc node keeps its attributes (pt1 / pt2 / pt3, directionVector,
  radius, toggleArc, sections, degree) on the scene (``ARC_PROP``); ``connectAttr arc.outputCurve shape.create``
  makes the shape the arc (operators/curves_math.arc3 / arc2, Maya's edit-point arc) and keeps it following later
  ``setAttr``. ``getAttr arc.radius`` reads the radius (the three-point arc's circle). A new ``nurbsCurve`` shape
  ``nameShape`` gets the transform ``name`` and is selected, like Maya.
- ``character ch -q -scheduler`` = the character's clip scheduler (``<ch>Scheduler``); ``clipSchedule`` on it (Trax
  Editor, operators/trax_clips): ``-q`` (one info line per clip: name, index, start, source start / end, scale, pre
  / post cycle, hold), ``-q -ci i -enable`` / ``-track``, ``-ci i -enable 0|1`` (Modify > Enable/Disable),
  ``-ci i -track n`` (the clip moves to clip track n), ``-instance src -start t`` (Library > Insert Clip),
  ``-blend (i, j)`` (Create > Blend: an ``animBlendInOut`` node; ``ls -type animBlendInOut`` lists them),
  ``-removeEmptyTracks``. Clip index = the order of the clips on the character's tracks.
- AddTimeWarp / DeleteTimeWarp (Key > Scene Time Warp): Maya's ``timewarp`` curve on ``time1`` (selected, like
  Maya); ``getAttr time1.enableTimewarp``, ``listConnections time1.timewarpIn_Raw``, ``nodeType`` / ``objExists``
  know it. Blender has no time remap curve: the new warp is Maya's identity warp, which changes no frame.
- PlaybackRangeStartEnd (Playback > Set Range to > Start/End): GUI Maya 2027.3 leaves the playback range as it is
  (parity 1703).
- DisableExpressions / EnableExpressions (Modify > Evaluate Nodes > Expressions): the check item
  (``Scene.allset_eval.expression``; operators/modify_maya).
- ``rotationInterpolation -c euler`` / ``none`` after a quaternion mode: like Maya each key's rotation is written
  back as the Euler angles nearest the key before it (Euler filter: ``(x + 180, 180 - y, z + 180)`` and whole turns),
  so the keys a slerp left as standard angles return to the artist's values (parity 1675).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import math

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

__all__ = ["createNode", "connectAttr", "getAttr", "setAttr", "nodeType", "objExists", "ls", "listConnections",
           "character", "clipSchedule", "AddTimeWarp", "DeleteTimeWarp", "PlaybackRangeStartEnd",
           "DisableExpressions", "EnableExpressions", "rotationInterpolation"]

_BASE = {}

ARC_PROP = "allset_arc_nodes"          # scene: {arc node: {"type", attributes ..., "out": shape}}
BLEND_PROP = "allset_trax_blends"      # scene: animBlendInOut node names made by clipSchedule -blend
WARP_PROP = "allset_timewarp"          # scene: the time warp curve's name ("" = none)
ARC_TYPES = ("makeThreePointCircularArc", "makeTwoPointCircularArc")
_ARC_DEFAULTS = {"pt1": (0.0, 0.0, 0.0), "pt2": (0.0, 0.0, 0.0), "pt3": (0.0, 0.0, 0.0),
                 "directionVector": (0.0, 1.0, 0.0), "radius": 1.0, "toggleArc": False, "sections": 8, "degree": 3}
_ARC_SHORT = {"p1": "pt1", "p2": "pt2", "p3": "pt3", "dv": "directionVector", "r": "radius", "ta": "toggleArc",
              "s": "sections", "d": "degree"}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("connectAttr", "getAttr", "setAttr", "nodeType", "objExists", "ls", "listConnections", "character",
                 "rotationInterpolation"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments")


def _plug(text):
    text = str(text).rsplit("|", 1)[-1]
    node, _sep, attr = text.partition(".")
    return node, attr


# --- circular arc nodes ----------------------------------------------------------------------------------------------

def _arcs(create=False):
    scene = bpy.context.scene
    if ARC_PROP not in scene:
        if not create:
            return {}
        scene[ARC_PROP] = {}
    return scene[ARC_PROP]


def _arc(name):
    return _arcs().get(str(name))


def _arc_value(rec, attr):
    v = rec.get(attr, _ARC_DEFAULTS[attr])
    return tuple(float(x) for x in v) if isinstance(_ARC_DEFAULTS[attr], tuple) else v


def _arc_curve(rec):
    """(MCurve in Blender world, radius in Maya units) of an arc node's attributes."""
    from ..operators import curves_math as cm
    from ..operators.curves_maya import MCurve
    pts = [tuple(_shim.from_maya([_shim._to_bu(x) for x in _arc_value(rec, a)])) for a in ("pt1", "pt2", "pt3")]
    sections, degree = int(_arc_value(rec, "sections")), int(_arc_value(rec, "degree"))
    if rec["type"] == "makeThreePointCircularArc":
        cvs, knots, deg = cm.arc3(pts[0], pts[1], pts[2], sections, degree)
        a, b = cm.sub(pts[1], pts[0]), cm.sub(pts[2], pts[0])
        n = cm.cross(a, b)
        nn = cm.dot(n, n)
        radius = 0.0
        if nn > 1e-24:
            centre = cm.add(pts[0], cm.mul(cm.add(cm.mul(cm.cross(n, a), cm.dot(b, b)),
                                                  cm.mul(cm.cross(b, n), cm.dot(a, a))), 1.0 / (2 * nn)))
            radius = _shim._from_bu(cm.norm(cm.sub(pts[0], centre)))
    else:
        normal = tuple(_shim.from_maya(_arc_value(rec, "directionVector")))
        radius = float(_arc_value(rec, "radius"))
        cvs, knots, deg = cm.arc2(pts[0], pts[1], normal, _shim._to_bu(radius), bool(_arc_value(rec, "toggleArc")),
                                  sections, degree)
    return MCurve(cvs, knots, deg), radius


def _rebuild(name):
    from ..operators.curves_maya import set_maya_curve
    rec = _arc(name)
    out = rec.get("out") if rec is not None else None
    ob = _shape_object(out) if out else None
    if ob is None:
        return
    curve, _r = _arc_curve(rec)
    set_maya_curve(ob, curve, world=True)
    ob.data.update_tag()
    _shim._view_layer()


def _shape_object(name):
    name = str(name).rsplit("|", 1)[-1]
    for ob in bpy.data.objects:
        if ob.type == 'CURVE' and (ob.name == name or _shim.shape_of(ob) == name):
            return ob
    return None


def _new_curve_shape(name):
    from ..operators.curves_maya import _new_curve_object
    shape = name or "curveShape1"
    base = shape[:-5] if shape.endswith("Shape") and len(shape) > 5 else "curve1"
    if bpy.data.objects.get(base) is not None:
        base = _shim.unique_name(base) if hasattr(_shim, "unique_name") else base + "1"
    ob = _new_curve_object(bpy.context, base, [])
    ob.data.name = shape
    ob.name = base
    _shim._select_only([ob])
    return shape


def createNode(*args, **kwargs):
    """``createNode makeThreePointCircularArc`` / ``makeTwoPointCircularArc`` / ``nurbsCurve`` [-n name]: returns
    the node's name (other node types: not supported)."""
    f = _Flags("createNode", kwargs)
    name = f.get("name", "n")
    f.get("skipSelect", "ss", False)
    f.done()
    types = [str(t) for t in _flatten(args)]
    if len(types) != 1:
        raise TypeError("createNode: give one node type")
    typ = types[0]
    if typ == "nurbsCurve":
        return _new_curve_shape(name)
    if typ not in ARC_TYPES:
        raise RuntimeError(f"createNode: the kit can't make a '{typ}' node")
    from .cmds_nodes import unique_node_name
    stem = "makeThreePointCircularArc1" if typ == ARC_TYPES[0] else "makeTwoPointCircularArc1"
    node = unique_node_name(str(name) if name else stem)
    _arcs(create=True)[node] = {"type": typ}
    return node


def connectAttr(*args, **kwargs):
    """``connectAttr arc.outputCurve shape.create``: the shape becomes the arc; everything else goes on."""
    plugs = [str(p) for p in _flatten(args)]
    if len(plugs) == 2:
        src, src_attr = _plug(plugs[0])
        dst, dst_attr = _plug(plugs[1])
        if _arc(src) is not None and src_attr in ("outputCurve", "oc") and dst_attr in ("create", "cr"):
            if _shape_object(dst) is None:
                raise RuntimeError(f"connectAttr: {dst} is not a NURBS curve shape")
            _arcs()[src]["out"] = dst
            _rebuild(src)
            return None
    return _BASE["connectAttr"](*args, **kwargs)


def _arc_attr(text):
    node, attr = _plug(text)
    rec = _arc(node)
    if rec is None or not attr:
        return None, None
    attr = _ARC_SHORT.get(attr, attr)
    if attr not in _ARC_DEFAULTS and attr not in ("outputCurve", "oc"):
        raise RuntimeError(f"No attribute '{attr}' on {node} ({rec['type']})")
    return node, attr


# --- time1 / time warp ---------------------------------------------------------------------------------------------

def _warp():
    return str(bpy.context.scene.get(WARP_PROP, "") or "")


def AddTimeWarp(*args, **kwargs):
    """Key > Scene Time Warp > Add Scene Time Warp: a ``timewarp`` curve on time1, selected (Maya's identity warp)."""
    from .cmds_nodes import select_nodes, unique_node_name
    _runtime("AddTimeWarp", args, kwargs)
    name = _warp() or unique_node_name("timewarp")
    bpy.context.scene[WARP_PROP] = name
    select_nodes([name])
    return None


def DeleteTimeWarp(*args, **kwargs):
    """Key > Scene Time Warp > Delete Scene Time Warp: the warp curve goes (it leaves the selection)."""
    from .cmds_nodes import select_nodes, extra_selection
    _runtime("DeleteTimeWarp", args, kwargs)
    name = _warp()
    if name:
        bpy.context.scene[WARP_PROP] = ""
        rest = [n for n in extra_selection() if n != name]
        select_nodes([o.name for o in _shim._selection()] + rest)
    return None


# --- wrapped attribute / node queries -------------------------------------------------------------------------------

def getAttr(*args, **kwargs):
    """``getAttr``; also arc node attributes and ``time1.enableTimewarp``."""
    if args:
        node, attr = _arc_attr(args[0])
        if node is not None:
            rec = _arc(node)
            if attr == "radius" and rec["type"] == ARC_TYPES[0]:
                return _arc_curve(rec)[1]
            v = _arc_value(rec, attr)
            return [v] if isinstance(v, tuple) else v
        if _plug(args[0]) in (("time1", "enableTimewarp"), ("time1", "etw")):
            return bool(_warp())
    return _BASE["getAttr"](*args, **kwargs)


def setAttr(*args, **kwargs):
    """``setAttr``; also arc node attributes (a connected shape follows)."""
    if args:
        node, attr = _arc_attr(args[0])
        if node is not None:
            values = [v for v in _flatten(args[1:])]
            if isinstance(_ARC_DEFAULTS[attr], tuple):
                if len(values) != 3:
                    raise RuntimeError(f"setAttr: {node}.{attr} takes three values")
                value = [float(v) for v in values]
            else:
                value = type(_ARC_DEFAULTS[attr])(values[0])
            _arcs()[node][attr] = value
            _rebuild(node)
            return None
    return _BASE["setAttr"](*args, **kwargs)


def nodeType(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        n = names[0].split(".")[0].rsplit("|", 1)[-1]
        if _arc(n) is not None:
            return _arc(n)["type"]
        if n and n == _warp():
            return "animCurveTT"
        if n in _blends():
            return "animBlendInOut"
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    n = str(name).split(".")[0].rsplit("|", 1)[-1]
    if not kwargs and (_arc(n) is not None or (n and n == _warp()) or n in _blends()):
        return True
    return _BASE["objExists"](name, **kwargs)


def ls(*args, **kwargs):
    """``ls``; ``-type animBlendInOut`` / ``animCurve`` / ``animCurveTT`` (no names) also list the Trax blends and the
    time warp curve."""
    res = _BASE["ls"](*args, **kwargs)
    typ = kwargs.get("type", kwargs.get("typ"))
    if list(_flatten(args)) or not set(kwargs) <= {"type", "typ"} or typ is None:
        return res
    extra = []
    if typ == "animBlendInOut":
        extra = list(_blends())
    elif typ in ("animCurve", "animCurveTT") and _warp():
        extra = [_warp()]
    elif typ in ARC_TYPES:
        extra = [n for n, rec in _arcs().items() if rec["type"] == typ]
    if not extra:
        return res
    res = list(res or [])
    return res + [n for n in extra if n not in res]


def listConnections(*args, **kwargs):
    """``listConnections``; ``time1.timewarpIn_Raw`` (or time1 with ``-type animCurve``) gives the time warp."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1:
        node, attr = _plug(names[0])
        typ = kwargs.get("type", kwargs.get("t"))
        if node == "time1" and (attr in ("timewarpIn_Raw", "twir", "timewarpIn_Hidden")
                                or (not attr and typ in ("animCurve", "animCurveTT"))):
            return [_warp()] if _warp() else []
    return _BASE["listConnections"](*args, **kwargs)


# --- Trax: character scheduler / clipSchedule ----------------------------------------------------------------------

SCHEDULER = "Scheduler"


def character(*args, **kwargs):
    """``character ch -q -scheduler``: the character's clip scheduler; everything else goes on."""
    q = kwargs.get("query", kwargs.get("q"))
    sched = kwargs.get("scheduler", kwargs.get("sc"))
    if q and sched:
        from ..operators import character_sets as cs
        names = [str(n) for n in _flatten(args)]
        if len(names) != 1 or cs.find(bpy.context.scene, names[0]) is None:
            raise RuntimeError("character: name one character set")
        return names[0] + SCHEDULER
    return _BASE["character"](*args, **kwargs)


def _blends():
    return list(bpy.context.scene.get(BLEND_PROP, ()))


def _members(sched):
    """The objects of the scheduler's character."""
    from ..operators import character_sets as cs
    name = str(sched)
    char = name[:-len(SCHEDULER)] if name.endswith(SCHEDULER) else name
    scene = bpy.context.scene
    ks = cs.find(scene, char)
    if ks is None:
        raise RuntimeError(f"clipSchedule: '{sched}' is not a clip scheduler")
    obs = []
    for ob in scene.objects:
        if ob.animation_data is not None and any(True for _ in _tc().clip_tracks(ob)):
            obs.append(ob)
    paths = set()
    for p in getattr(ks, "paths", ()):
        idb = getattr(p, "id", None)
        if idb is not None:
            paths.add(idb.name)
    return [o for o in obs if not paths or o.name in paths]


def _tc():
    from ..operators import trax_clips
    return trax_clips


def _clips(obs):
    """Instance names in clip index order (bottom track first, then time)."""
    found = {}
    for ob in obs:
        for ti, tr in enumerate(_tc().clip_tracks(ob)):
            for st in tr.strips:
                found.setdefault(st.name, (ti, st.frame_start))
    return sorted(found, key=found.get)


def _rows(obs, name):
    return [(ob, tr, st) for ob, tr, st in _tc().instances(bpy.context.scene, name) if ob in obs]


def _track_of(ob, tr):
    return _tc().clip_tracks(ob).index(tr) + 1


def _move_to_track(ob, tr, st, number):
    """Move strip ``st`` of ``ob`` to clip track ``number`` (1 = bottom), making the tracks below it as needed."""
    tc = _tc()
    scene = bpy.context.scene
    while len(tc.clip_tracks(ob)) < number:
        tc.new_track(scene, ob)
    dest = tc.clip_tracks(ob)[number - 1]
    if dest == tr:
        return st
    if any(o.frame_start < st.frame_end and st.frame_start < o.frame_end for o in dest.strips):
        return st                   # Maya puts an overlapping clip on a track of its own: it stays on its new track
    props = {k: getattr(st, k) for k in ("action_frame_start", "action_frame_end", "scale", "repeat", "blend_type",
                                         "influence", "mute", "blend_in", "blend_out", "use_auto_blend",
                                         "extrapolation", "frame_start")}
    act, slot, name = st.action, st.action_slot, st.name
    new = dest.strips.new(name, int(math.floor(props["frame_start"])), act)
    new.action_slot = slot
    new.action_frame_start, new.action_frame_end = props["action_frame_start"], props["action_frame_end"]
    new.scale, new.repeat = props["scale"], props["repeat"]
    new.frame_start_ui = props["frame_start"]
    for k in ("blend_type", "influence", "mute", "use_auto_blend", "blend_in", "blend_out"):
        setattr(new, k, props[k])
    tr.strips.remove(st)
    new.name = name                 # the strip names are unique per object: the copy was made while st existed
    tc.settle(ob)
    return new


def _info(obs, index, name):
    rows = _rows(obs, name)
    st = rows[0][2]
    start = min(r[2].frame_start for r in rows)
    vals = (start, st.action_frame_start, st.action_frame_end, st.scale, 0.0, max(st.repeat - 1.0, 0.0), 0.0)
    return f"{name},{index}," + ",".join(f"{v:.6f}" for v in vals) + "\n"


def clipSchedule(*args, **kwargs):
    """Trax clip scheduling on a character's scheduler (see the module notes)."""
    f = _Flags("clipSchedule", kwargs)
    query = f.get("query", "q", False)
    f.get("edit", "e", False)
    ci = f.get("clipIndex", "ci")
    enable = f.get("enable", "en")
    track = f.get("track", "t")
    instance = f.get("instance", "ins")
    start = f.get("start", "s")
    blend = f.get("blend", "b")
    remove_empty = f.get("removeEmptyTracks", "ret", False)
    f.done()
    names = [str(n) for n in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("clipSchedule: name the clip scheduler")
    tc = _tc()
    scene = bpy.context.scene
    obs = _members(names[0])
    clips = _clips(obs)

    def clip_at(i):
        if i is None or not 0 <= int(i) < len(clips):
            raise RuntimeError(f"clipSchedule: no clip at index {i}")
        return clips[int(i)]
    if query:
        if ci is None:
            return [_info(obs, i, n) for i, n in enumerate(clips)] or None
        rows = _rows(obs, clip_at(ci))
        if enable is not None:
            return any(not st.mute for _o, _t, st in rows)
        if track is not None:
            ob, tr, _st = rows[0]
            return _track_of(ob, tr)
        return None
    if instance is not None:
        act = bpy.data.actions.get(str(instance))
        if act is None or not tc.is_source(act):
            raise RuntimeError(f"clipSchedule: No source clip named '{instance}'")
        made = tc.insert_instance(scene, act, float(start if start is not None else scene.frame_current))
        if made is not None and track is not None:
            for ob, tr, st in tc.instances(scene, made):
                _move_to_track(ob, tr, st, int(track))
        bpy.context.view_layer.update()
        return clips.index(made) if made in clips else len(_clips(obs)) - 1
    if blend is not None:
        pair = [int(i) for i in _flatten([blend])]
        if len(pair) != 2:
            raise RuntimeError("clipSchedule: -blend takes two clip indices")
        tc.blend(scene, clip_at(pair[0]), clip_at(pair[1]))
        from .cmds_nodes import unique_node_name
        node = unique_node_name("animBlendInOut1")
        scene[BLEND_PROP] = _blends() + [node]
        bpy.context.view_layer.update()
        return node
    if ci is not None:
        name = clip_at(ci)
        for ob, tr, st in _rows(obs, name):
            if enable is not None:
                st.mute = not bool(enable)
                ob.update_tag(refresh={'TIME'})
            if track is not None:
                _move_to_track(ob, tr, st, int(track))
    if remove_empty:
        for ob in obs:
            tc.remove_empty_tracks(ob)
            tc.settle(ob)
    bpy.context.view_layer.update()
    return None


# --- runtime commands ------------------------------------------------------------------------------------------------

def PlaybackRangeStartEnd(*args, **kwargs):
    """Playback > Set Range to > Start/End: GUI Maya 2027.3 keeps the playback range (parity 1703)."""
    _runtime("PlaybackRangeStartEnd", args, kwargs)
    return None


def _set_expressions(on):
    bpy.context.scene.allset_eval.expression = on
    _shim._view_layer()


def DisableExpressions(*args, **kwargs):
    """Modify > Evaluate Nodes > Expressions off."""
    _runtime("DisableExpressions", args, kwargs)
    _set_expressions(False)
    return None


def EnableExpressions(*args, **kwargs):
    """Modify > Evaluate Nodes > Expressions on."""
    _runtime("EnableExpressions", args, kwargs)
    _set_expressions(True)
    return None


# --- rotationInterpolation: back to Euler -----------------------------------------------------------------------------

def _nearest(prev, e):
    """The Euler triple (degrees) for rotation ``e`` nearest ``prev``: e or its flip, each angle by whole turns."""
    best = None
    for cand in (e, (e[0] + 180.0, 180.0 - e[1], e[2] + 180.0)):
        c = [a + 360.0 * round((p - a) / 360.0) for a, p in zip(cand, prev)]
        d = sum(abs(a - p) for a, p in zip(c, prev))
        if best is None or d < best[0] - 1e-9:
            best = (d, c)
    return best[1]


def _euler_filter(ob, curves):
    from . import cmds_graph_ops as go
    from .cmds_anim import _point_at, _move_value
    keys = ("rx", "ry", "rz")
    if any(k not in curves for k in keys):
        return
    times = sorted({round(kp.co.x, 6) for fc in curves.values() for kp in fc.keyframe_points})
    prev = None
    for t in times:
        pts = [_point_at(curves[k], t) for k in keys]
        if any(p is None for p in pts):
            prev = None
            continue
        e = [go._mv(ob, k, p.co.y) for k, p in zip(keys, pts)]
        if prev is not None:
            new = _nearest(prev, e)
            for k, p, old, v in zip(keys, pts, e, new):
                if abs(old - v) > 1e-9:
                    _move_value(p, go._iv(ob, k, v))
            e = new
        prev = e
    for fc in curves.values():
        go._ops2()._rekey(fc)


def rotationInterpolation(*args, **kwargs):
    """``rotationInterpolation -c euler`` / ``none`` after a quaternion mode: the keys get Euler-filtered (Maya);
    everything else as registered before (cmds_graph_ops)."""
    conv = kwargs.get("convert", kwargs.get("c"))
    if conv not in ("euler", "none") or kwargs.get("query") or kwargs.get("q"):
        return _BASE["rotationInterpolation"](*args, **kwargs)
    from . import cmds_graph_ops as go
    from .cmds_shim import _cb
    targets = go._curve_targets(args or go._selection())
    cb = _cb()
    was = {ob: {k: go._stored_mode(cb.fcurve(ob, k)) for k in keys} for ob, keys in targets.items()}
    res = _BASE["rotationInterpolation"](*args, **kwargs)
    touched = []
    for ob, modes in was.items():
        if not any(m.startswith("quaternion") for m in modes.values()):
            continue
        curves = {k: cb.fcurve(ob, k) for k in ("rx", "ry", "rz") if cb.fcurve(ob, k) is not None}
        _euler_filter(ob, curves)
        touched += [(ob, k) for k in curves]
    if touched:
        from .cmds_anim import refresh
        refresh(touched)
    return res
