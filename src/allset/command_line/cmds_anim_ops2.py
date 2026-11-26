# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: animation layers (animLayer), character sets (character) and Graph Editor commands
(filterCurve, snapKey, keyframe -option over, listConnections -type animCurve), built on the kit's operators.

- animLayer = the kit's animation layers (``operators/anim_layers.py``: NLA tracks per member object, scene-wide layer
  list whose first entry is BaseAnimation, Additive = COMBINE strip, Override = REPLACE, weight = strip influence,
  mute = track mute). ``setKeyframe -animLayer L -value v`` keys layer L so the result is v, like Maya
  (``anim_layer_keys.key``).
- character = the kit's character sets (``operators/character_sets.py``: a Blender Keying Set per Maya character);
  ``setKeyframe <character>`` keys every member and its curves are named ``<character>_<node>_<attr>`` like Maya's
  (``keyframe -q -name``); a character name works wherever ``keyframe`` / ``setKeyframe`` take a node.
- filterCurve: Euler (default; Maya's filter: per key, the rotation or its equivalent first + 180, 180 - middle,
  last + 180 in the node's rotate order, each angle unrolled by 360 towards the previous key, whichever turns less)
  and Simplify (keys dropped while the curve without them stays within the value tolerance).
- snapKey: key times to a multiple of ``-timeMultiple`` (default 1), values to ``-valueMultiple``.
- keyframe -edit -option over: a key moved onto another key is kept beside it (Maya keeps both), not replaced.
Registered into cmds_shim by ``_extend_shim``.
"""

import math

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _cb, to_internal, from_internal
from .cmds_anim import EPS, _range, _targets, _times, _move_value, curve_name, curve_points, long_attr, refresh

CURVES = "allset_character_curves"     # Scene: {"<object>|<channel key>": character name} (curve naming)


# --- helpers ---------------------------------------------------------------------------------------------------------

def _scene():
    return bpy.context.scene


def _maya_value(ob, key, y):
    return float(from_internal(key, y, ob))


def _internal(ob, key, v):
    return float(to_internal(key, v, ob))


def _rekey(fc):
    """Sort and redo Maya's handles without merging keys that share a time (Blender's update deduplicates)."""
    from ..operators import maya_tangents
    fc.keyframe_points.sort()
    fc.keyframe_points.handles_recalc()
    maya_tangents.apply(fc)


# --- character sets --------------------------------------------------------------------------------------------------

def _cs():
    from ..operators import character_sets
    return character_sets


def _character(name):
    if not isinstance(name, str) or bpy.data.objects.get(name.rsplit("|", 1)[-1]) is not None:
        return None
    return _cs().find(_scene(), name)


def _member_plugs(ks):
    cs = _cs()
    return [cs.member_name(p) for p in cs.all_paths(_scene(), ks) if p.id is not None]


def _expand(args):
    """Command arguments with character names replaced by their member plugs."""
    out = []
    for a in _flatten(args):
        ks = _character(a)
        out.extend(_member_plugs(ks) if ks is not None else [a])
    return out


def _triples(names, excluded):
    """(ID, data path, index) of objects (their keyable channels but the ``excluded`` kinds) or plugs."""
    cs = _cs()
    out = []
    for n in _flatten(names):
        n = str(n)
        if "." in n.rsplit("|", 1)[-1]:
            ob, attr = _shim._split_attr(n)
            keys = _shim.channel_keys(ob, attr)
            if not keys:
                raise ValueError(f"No attribute '{attr}' on {ob.name}")
            out += list(cs.node_paths(ob, keys))
        else:
            ob = _shim._object(n)
            out += list(cs.node_paths(ob, cs.create_keys(ob, excluded)))
    return out


def character(*args, **kwargs):
    """``character objects / plugs -name n`` = Key > Create Character Set (every keyable attribute but the -exclude*
    kinds; the new set is current); ``-add c`` / ``-remove c`` edit a set's members; ``-q`` its members (subcharacters
    last). Returns the character name."""
    f = _Flags("character", kwargs)
    query = f.get("query", "q", False)
    name = f.get("name", "n", "")
    add = f.get("add", "add")
    remove = f.get("remove", "rm")
    kinds = []
    for flag, short, kind in (("excludeTranslate", "et", "LOC"), ("excludeRotate", "er", "ROT"),
                              ("excludeScale", "es", "SCALE"), ("excludeVisibility", "ev", "VIS"),
                              ("excludeDynamic", "ed", "CUSTOM")):
        if f.get(flag, short, False):
            kinds.append(kind)
    f.get("empty", "em", False)
    f.get("edit", "e", False)
    f.get("forceElement", "fe")
    nodes_only = f.get("nodesOnly", "no", False)
    f.done()
    cs = _cs()
    scene = _scene()
    if query:
        names = list(_flatten(args))
        ks = _character(str(names[0])) if names else cs.current(scene)
        if ks is None:
            raise RuntimeError("character: no character set")
        members = cs.member_names(scene, ks)
        if nodes_only:
            # Maya: the node of each member attribute (one entry per attribute, so a node repeats), the last
            # added member first
            return [str(m).split(".", 1)[0] for m in reversed(members or [])] or None
        return members
    if add is not None or remove is not None:
        ks = _character(str(add if add is not None else remove))
        if ks is None:
            raise RuntimeError(f"character: No character set named '{add if add is not None else remove}'")
        triples = _triples(args or [o.name for o in _shim._selection()], tuple(kinds))
        (cs.add_members if add is not None else cs.remove_members)(ks, triples)
        return ks.bl_label
    triples = _triples(args or [o.name for o in _shim._selection()], tuple(kinds))
    taken = {k.bl_label for k in scene.keying_sets} | {o.name for o in bpy.data.objects}
    label = cs.unique_name(taken, name, "character") if name else cs.next_name(taken, "character")
    ks = scene.keying_sets.new(idname="", name=label)
    ks.bl_label = label
    cs.add_members(ks, triples)
    cs.set_current(scene, ks)
    return label


def _record_character_curves(ks):
    scene = _scene()
    cs = _cs()
    rec = dict(scene.get(CURVES, {}))
    for p in cs.all_paths(scene, ks):
        if isinstance(p.id, bpy.types.Object):
            key = cs.channel_key_of(p.data_path, p.array_index)
            if key is not None:
                rec.setdefault(f"{p.id.name}|{key}", ks.bl_label)
    scene[CURVES] = rec


def _curve_name(ob, key):
    owner = _scene().get(CURVES, {}).get(f"{ob.name}|{key}")
    base = curve_name(ob, key)
    return f"{owner}_{base}" if owner else base


# --- animation layers ------------------------------------------------------------------------------------------------

def _al():
    from ..operators import anim_layers
    return anim_layers


def _layer(name):
    al = _al()
    return next((e for e in al.layers(_scene()) if e.name == str(name)), None)


def _plug_keys(names):
    """[(object, [channel keys])] of plugs / objects (an object: its keyable channels)."""
    out = []
    for n in _flatten(names):
        n = str(n)
        if "." in n.rsplit("|", 1)[-1]:
            ob, attr = _shim._split_attr(n)
            out.append((ob, list(_shim.channel_keys(ob, attr) or ())))
        else:
            ob = _shim._object(n)
            from ..operators import time_keys
            out.append((ob, list(time_keys.keyable_channels(ob))))
    return out


def animLayer(*args, **kwargs):
    """``animLayer name`` creates a layer under BaseAnimation (made with the first layer; ``-override`` = Override,
    else Additive; ``-addSelectedObjects`` = Add Selected Objects); ``-e`` -weight / -mute / -solo / -lock /
    -override / -addSelectedObjects / -removeSelectedObjects / -attribute / -removeAttribute; ``-q`` -root /
    -children / -parent / -weight / -mute / -solo / -lock / -override / -attribute / -affectedLayers."""
    f = _Flags("animLayer", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    override = f.get("override", "o")
    aso = f.get("addSelectedObjects", "aso", False)
    rso = f.get("removeSelectedObjects", "rso", False)
    weight = f.get("weight", "w")
    mute = f.get("mute", "m")
    solo = f.get("solo", "s")
    lock = f.get("lock", "l")
    root = f.get("root", "r", False)
    children = f.get("children", "c", False)
    parent = f.get("parent", "p", False)
    attribute = f.get("attribute", "at")
    rm_attr = f.get("removeAttribute", "ra")
    affected = f.get("affectedLayers", "afl", False)
    f.get("passthrough", "pth", True)
    f.get("preferred", "prf")
    sel = f.get("selected", "sel")
    f.done()
    al = _al()
    scene = _scene()
    names = [str(n) for n in _flatten(args)]
    if query:
        ls = al.layers(scene)
        if root:
            return al.BASE if len(ls) else None
        if affected:
            out = []
            for ob, keys in _plug_keys(names):
                for e in reversed(list(ls)):
                    if e.name == al.BASE or e.name in out:
                        continue
                    for key in keys:
                        path, idx, _k = _cb().channel_path(key, ob)
                        if al.is_member(ob, e.name, path, idx):
                            out.append(e.name)
                            break
            return out + ([al.BASE] if len(ls) else [])
        e = _layer(names[0]) if names else al.selected(scene)
        if e is None:
            raise RuntimeError(f"animLayer: No animation layer '{names[0] if names else ''}'")
        if children:
            return [x.name for x in ls if x.name != al.BASE] if e.name == al.BASE else None
        if parent:
            return al.BASE if e.name != al.BASE else None
        if weight is not None and weight is not False:
            return float(e.weight)
        if mute is not None:
            return bool(e.mute)
        if solo is not None:
            return bool(e.solo)
        if lock is not None:
            return bool(e.lock)
        if override is not None:
            return bool(e.override)
        if sel is not None:
            return bool(e.picked)
        if attribute is not None:
            out = []
            for ob in al.members(scene, e.name):
                if isinstance(ob, bpy.types.Object):
                    out += [f"{ob.name}.{long_attr(k)}" for k in al.member_keys(ob, e.name)]
            return out or None
        return e.name
    if edit:
        e = _layer(names[0]) if names else al.selected(scene)
        if e is None:
            raise RuntimeError(f"animLayer: No animation layer '{names[0] if names else ''}'")
    else:
        ls = al.ensure_list(scene)
        taken = {x.name for x in ls} | {o.name for o in bpy.data.objects}
        name = names[0] if names else al.unique_name(scene)
        if name in taken:
            from ..operators import naming
            base = naming.base_name(name) if hasattr(naming, "base_name") else name.rstrip("0123456789")
            name = f"{base}{naming.next_number(base, taken)}"
        e = ls.add()
        e.name = name
        scene.allset_anim_layer_index = len(ls) - 1
    if override is not None:
        e.override = bool(override)
    if weight is not None:
        e.weight = float(weight)
    if mute is not None:
        e.mute = bool(mute)
    if solo is not None:
        e.solo = bool(solo)
    if lock is not None:
        e.lock = bool(lock)
    if sel is not None and edit:
        # Layer Editor selection (Merge Layers acts on it): the kit's picked flags, the last selected is the current
        e.picked = bool(sel)
        if sel:
            i = next(i for i, x in enumerate(al.layers(scene)) if x.name == e.name)
            if scene.allset_anim_layer_index != i:
                scene.allset_anim_layer_index = i
    if aso or rso:
        for ob in _shim._selection():
            if aso:
                al.add_object(scene, ob, e.name)
            else:
                al.remove_object(scene, ob, e.name)
    for plugs, adding in ((attribute, True), (rm_attr, False)):
        if plugs is None:
            continue
        for ob, keys in _plug_keys(plugs):
            (al.add_attrs if adding else al.remove_attrs)(scene, ob, e.name, keys)
    al.sync(scene)
    bpy.context.view_layer.update()
    return e.name


def _key_on_layer(layer, args, at, t, v):
    al = _al()
    e = _layer(layer)
    if e is None:
        raise RuntimeError(f"setKeyframe: No animation layer '{layer}'")
    scene = _scene()
    times = _times(t) or [scene.frame_current + scene.frame_subframe]
    cb = _cb()
    n = 0
    for ob, keys in _targets(args, at, "keyable"):
        for key in keys:
            path, idx, _kind = cb.channel_path(key, ob)
            for frame in times:
                if e.name != al.BASE and not al.is_member(ob, e.name, path, idx):
                    continue
                value = None if v is None else _internal(ob, key, float(v))
                n += bool(al.key(ob, path, idx, frame, value, scene, e.name))
    scene.frame_set(scene.frame_current)
    return n


# --- Graph Editor commands -------------------------------------------------------------------------------------------

def _unroll(v, prev):
    return v + 360.0 * round((prev - v) / 360.0)


def _euler_curve(ob, key, fc):
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    prev = None
    for kp in pts:
        v = _maya_value(ob, key, kp.co.y)
        if prev is not None:
            v = _unroll(v, prev)
            _move_value(kp, _internal(ob, key, v))
        prev = v


def _euler_object(ob, curves):
    """Maya's Euler filter on an object's three rotate curves keyed at the same times; False when they aren't."""
    from .. import axis_display
    pts = {k: sorted(fc.keyframe_points, key=lambda p: p.co.x) for k, fc in curves.items()}
    times = [[p.co.x for p in pts[k]] for k in ("rx", "ry", "rz")]
    if any(len(t) != len(times[0]) or any(abs(a - b) > EPS for a, b in zip(t, times[0])) for t in times):
        return False
    order = (axis_display.maya_order(ob.rotation_mode) or "xyz").lower()
    mid = "r" + order[1]
    prev = None
    for i in range(len(times[0])):
        cur = {k: _maya_value(ob, k, pts[k][i].co.y) for k in pts}
        if prev is not None:
            alt = {k: (180.0 - cur[k]) if k == mid else cur[k] + 180.0 for k in cur}
            best = None
            for cand in (cur, alt):
                c = {k: _unroll(cand[k], prev[k]) for k in cand}
                d = sum(abs(c[k] - prev[k]) for k in c)
                if best is None or d < best[0] - 1e-9:
                    best = (d, c)
            cur = best[1]
            for k in pts:
                _move_value(pts[k][i], _internal(ob, k, cur[k]))
        prev = cur
    return True


def simplify_keep(times, values, value_tol, time_tol, fps):
    """Indices of the keys Maya's Simplify Curve keeps (identified on 300 random curves, parity/probes p19-p22,
    a44-a48). One forward sweep from the last kept key ``a``: key ``j`` is dropped when it lies within
    ``value_tol`` x (the curve's value range) of the straight line from ``a`` to key ``j + 1``; otherwise it is
    still dropped when the next key is closer than ``time_tol`` seconds and the run of close keys (from the last
    key dropped by value, else from the key after ``a``, restarting where two keys are ``time_tol`` apart) is
    still shorter than ``time_tol``. The end keys stay."""
    n = len(times)
    if n < 3:
        return list(range(n))
    thr = value_tol * (max(values) - min(values))
    gap = time_tol * fps
    keep, a, start = [0], 0, None
    for j in range(1, n - 1):
        b = j + 1
        line = values[a] + (values[b] - values[a]) * (times[j] - times[a]) / (times[b] - times[a])
        if abs(values[j] - line) <= thr:
            start = times[j]
            continue
        if j > a + 1 and times[j] - times[j - 1] >= gap - 1e-9:
            start = times[j]
        run_start = times[a + 1] if start is None else start
        if times[b] - times[j] < gap - 1e-9 and times[j] - run_start < gap - 1e-9:
            continue
        keep.append(j)
        a, start = j, None
    keep.append(n - 1)
    return keep


def _simplify(ob, key, fc, value_tol, time_tol):
    """Graph Editor > Simplify Curve on one curve: Maya's key choice (``simplify_keep``), kept keys keep their
    values and get Auto tangents."""
    pts = sorted(fc.keyframe_points, key=lambda p: p.co.x)
    if len(pts) < 3:
        return
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    times = [p.co.x for p in pts]
    values = [_maya_value(ob, key, p.co.y) for p in pts]
    kept = set(simplify_keep(times, values, value_tol, time_tol, fps))
    from ..operators import maya_tangents
    for i in sorted((i for i in range(len(pts)) if i not in kept), reverse=True):
        fc.keyframe_points.remove(pts[i], fast=True)
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'
        kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
    fc.update()
    maya_tangents._store(fc, [kp.co.x for kp in fc.keyframe_points], ["-"] * (2 * len(fc.keyframe_points)))
    maya_tangents.apply(fc)


def filterCurve(*args, **kwargs):
    """Graph Editor > Curves > Euler Filter (default ``-filter euler``) / Simplify Curve (``-filter simplify``) on
    the named objects' / plugs' animated channels; resample, keyReducer, keySync, gaussian, butterworth and
    peakRemover are cmds_graph_ops'. Returns the number of curves filtered."""
    f = _Flags("filterCurve", kwargs)
    kind = str(f.get("filter", "f", "euler"))
    time_tol = float(f.get("timeTolerance", "tto", 0.0))       # Maya's defaults (parity/probes a48)
    value_tol = float(f.get("tolerance", "tol", 0.001))
    f.get("startTime", "stt")
    f.get("endTime", "end")
    f.get("selectedKeys", "sk", False)
    f.get("keepKeysOnFrame", "kof", False)
    f.get("maxTimeStep", "mxs")
    f.get("minTimeStep", "mns")
    flags = {"period": f.get("period", "per"), "precision": f.get("precision", "pre"),
             "precisionMode": f.get("precisionMode", "pm"), "cutoffFrequency": f.get("cutoffFrequency", "cof"),
             "samplingRate": f.get("samplingRate", "sr"), "width": f.get("width", "w"),
             "sampleCount": f.get("sampleCount", "sc")}
    f.get("kernel", "ker")
    flags_ks = f.get("keySync", "ks", False)
    f.get("preserveKeyTangent", "pkt")
    f.get("useQuaternion", "uq", False)
    f.done()
    from . import cmds_graph_ops
    names = list(_flatten(args)) or None
    cb = _cb()
    n, touched = 0, []
    groups = {}                     # one entry per object: plugs of one node (box.tx box.ty) filter together (keySync)
    for ob, keys in _targets(names or [], None, "animated"):
        have = groups.setdefault(ob, [])
        have += [k for k in keys if k not in have]
    for ob, keys in groups.items():
        curves = {k: cb.fcurve(ob, k) for k in keys}
        curves = {k: fc for k, fc in curves.items() if fc is not None and len(fc.keyframe_points)}
        if kind == "euler":
            rot = {k: fc for k, fc in curves.items() if k in ("rx", "ry", "rz")}
            if not (len(rot) == 3 and _euler_object(ob, rot)):
                for k, fc in rot.items():
                    _euler_curve(ob, k, fc)
            done = rot
        elif kind == "simplify":
            for k, fc in curves.items():
                _simplify(ob, k, fc, value_tol, time_tol)
            done = curves
        elif kind in cmds_graph_ops.FILTERS or kind == "keySync":
            names_done = cmds_graph_ops.run_filter(kind, ob, curves, flags)
            if kind == "keyReducer" and flags_ks:
                names_done += cmds_graph_ops.key_sync(ob, curves)
            done = {k: cb.fcurve(ob, k) for k in dict.fromkeys(names_done)}
        else:
            raise RuntimeError(f"filterCurve: filter '{kind}' is not supported in Maya Workflow Kit")
        for k, fc in done.items():
            _rekey(fc)
            touched.append((ob, k))
            n += 1
    refresh(touched)
    return n


def _snap(x, m):
    return math.floor(x / m + 0.5) * m


def snapKey(*args, **kwargs):
    """Graph Editor > Keys > Snap: key times to multiples of ``-timeMultiple`` (default 1), with
    ``-valueMultiple`` values to its multiples. Returns the number of curves snapped."""
    f = _Flags("snapKey", kwargs)
    at = f.get("attribute", "at")
    t = f.get("time", "t")
    tm = f.get("timeMultiple", "tm")
    vm = f.get("valueMultiple", "vm")
    f.get("index", None)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("float", "f")
    f.get("includeUpperBound", "iub", True)
    f.get("animation", "an", "keysOrObjects.")
    f.done()
    if tm is None and vm is None:
        tm = 1.0
    a, b = _range(t)
    cb = _cb()
    n, touched = 0, []
    for ob, keys in _targets(_expand(args), at, "animated"):
        for key in keys:
            fc = cb.fcurve(ob, key)
            if fc is None:
                continue
            pts = curve_points(fc, a, b)
            if not pts:
                continue
            for kp in pts:
                if tm:
                    dx = _snap(kp.co.x, float(tm)) - kp.co.x
                    kp.co.x += dx
                    kp.handle_left.x += dx
                    kp.handle_right.x += dx
                if vm:
                    v = _snap(_maya_value(ob, key, kp.co.y), float(vm))
                    _move_value(kp, _internal(ob, key, v))
            _rekey(fc)
            touched.append((ob, key))
            n += 1
    refresh(touched)
    return n


def _keyframe_over(fn, args, kwargs):
    """``keyframe -e -option over -tc``: the moved keys keep their own place even on another key's time."""
    f = dict(kwargs)
    at = f.get("attribute", f.get("at"))
    t = f.get("time", f.get("t"))
    tc = f.get("timeChange", f.get("tc"))
    vc = f.get("valueChange", f.get("vc"))
    relative = f.get("relative", f.get("r", False))
    a, b = _range(t)
    cb = _cb()
    n, touched = 0, []
    for ob, keys in _targets(args, at, "animated"):
        for key in keys:
            fc = cb.fcurve(ob, key)
            pts = curve_points(fc, a, b) if fc is not None else []
            if not pts:
                continue
            for kp in pts:
                if tc is not None:
                    dx = float(tc) if relative else float(tc) - kp.co.x
                    kp.co.x += dx
                    kp.handle_left.x += dx
                    kp.handle_right.x += dx
                if vc is not None:
                    v = _maya_value(ob, key, kp.co.y) + float(vc) if relative else float(vc)
                    _move_value(kp, _internal(ob, key, v))
            _rekey(fc)
            touched.append((ob, key))
            n += 1
    refresh(touched)
    return n


# --- wrappers on the shim's commands ---------------------------------------------------------------------------------

def _get(kwargs, long, short):
    for k in (long, short):
        if k in kwargs:
            return kwargs[k]
    return None


def _wrap_set_keyframe(old):
    def setKeyframe(*args, **kwargs):
        layer = _get(kwargs, "animLayer", "al")
        chars = [ks for ks in (_character(a) for a in _flatten(args)) if ks is not None]
        args = tuple(_expand(args)) if chars else args
        if layer is not None:
            kw = {k: v for k, v in kwargs.items() if k not in ("animLayer", "al")}
            f = _Flags("setKeyframe", kw)
            at = f.get("attribute", "at")
            t = f.get("time", "t")
            v = f.get("value", "v")
            for flag, short in (("inTangentType", "itt"), ("outTangentType", "ott"), ("breakdown", "bd"),
                                ("hierarchy", "hi"), ("shape", "s"), ("controlPoints", "cp")):
                f.get(flag, short)
            f.done()
            return _key_on_layer(layer, args, at, t, v)
        if not chars and not args and not _shim._selection():
            cur = _cs().current(_scene())         # Maya: Set Key with a current character keys its members
            if cur is not None:
                chars, args = [cur], tuple(_member_plugs(cur))
        n = old(*args, **kwargs)
        for ks in chars:
            _record_character_curves(ks)
        return n
    return setKeyframe


def _wrap_keyframe(old):
    def keyframe(*args, **kwargs):
        if any(_character(a) is not None for a in _flatten(args)):
            args = tuple(_expand(args))
        opt = _get(kwargs, "option", "o")
        edit = _get(kwargs, "edit", "e")
        query = _get(kwargs, "query", "q")
        if opt == "over" and edit and not query:
            return _keyframe_over(old, args, kwargs)
        res = old(*args, **kwargs)
        if query and _get(kwargs, "name", "n") and res and _scene().get(CURVES):
            groups = _targets(args, _get(kwargs, "attribute", "at"), "animated")
            names = [_curve_name(ob, k) for ob, keys in groups for k in keys if _cb().fcurve(ob, k) is not None]
            return names or res
        return res
    return keyframe


def _wrap_node_type(old):
    def nodeType(*args, **kwargs):
        names = list(_flatten(args))
        if len(names) == 1 and not kwargs and bpy.data.objects.get(str(names[0])) is None:
            if _layer(names[0]) is not None:
                return "animLayer"
            if _character(str(names[0])) is not None:
                return "character"
        return old(*args, **kwargs)
    return nodeType


_ANIM_CURVE_TYPES = ("animCurve", "animCurveTL", "animCurveTA", "animCurveTU", "animCurveTT")


def _wrap_list_connections(old):
    def listConnections(*args, **kwargs):
        typ = _get(kwargs, "type", "t")
        if typ in _ANIM_CURVE_TYPES and not _get(kwargs, "plugs", "p"):
            names = [str(a) for a in _flatten(args)]
            try:
                groups = _targets(names, None, "animated")
            except (ValueError, RuntimeError):
                groups = []
            cb = _cb()
            out = []
            for ob, keys in groups:
                for k in keys:
                    fc = cb.fcurve(ob, k)
                    if fc is None or not len(fc.keyframe_points):
                        continue
                    kind = {"t": "animCurveTL", "r": "animCurveTA"}.get(k[:1], "animCurveTU")
                    if typ == "animCurve" or typ == kind:
                        out.append(_curve_name(ob, k))
            return out or None
        return old(*args, **kwargs)
    return listConnections


def _dag_rank():
    """{node name: rank} in Maya's DAG walk: siblings in Outliner order, a transform, its shape, then its children."""
    from ..ui import outliner_order
    everything = [o for o in _scene().objects if not _shim.internal(o)]
    order = dict(outliner_order.numbers(everything))
    rank = {}

    def walk(obs):
        for ob in sorted(obs, key=lambda o: order.get(o, 0)):
            rank.setdefault(ob.name, len(rank))
            rank.setdefault(_shim._long_name(ob), rank[ob.name])
            sh = _shim.shape_of(ob)
            if sh:
                rank.setdefault(sh, len(rank))
                rank.setdefault(f"{_shim._long_name(ob)}|{sh}", rank[sh])
            walk(ob.children)
    walk([o for o in everything if o.parent is None])
    return rank


def _wrap_ls(old):
    def ls(*args, **kwargs):
        res = old(*args, **kwargs)
        if kwargs.get("dag") and not args and not _get(kwargs, "selection", "sl") and isinstance(res, list):
            rank = _dag_rank()
            res = sorted(res, key=lambda n: (rank.get(n, -1) if n.lstrip("|") in _shim.DEFAULT_CAMERAS
                                             else rank.get(n, len(rank))))
        return res
    return ls


def _extend_shim():
    """Wrap setKeyframe (-animLayer, characters), keyframe (characters, -option over, curve names), nodeType
    (animLayer / character) and listConnections -type animCurve once cmds_shim has loaded."""
    for name, wrap in (("setKeyframe", _wrap_set_keyframe), ("keyframe", _wrap_keyframe),
                       ("nodeType", _wrap_node_type), ("listConnections", _wrap_list_connections),
                       ("ls", _wrap_ls)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


# --- Outliner order: reorder ----------------------------------------------------------------------------------------

def reorder(*args, **kwargs):
    """``reorder -front / -back / -relative n`` = the Outliner's sibling order (the kit's creation order numbers,
    ``ui/outliner_order.py``, which listRelatives / ls / the Outliner sort by). Several nodes keep their relative
    order; -relative is clamped at the ends. Returns None."""
    from ..ui import outliner_order
    f = _Flags("reorder", kwargs)
    front = f.get("front", "f", False)
    back = f.get("back", "b", False)
    rel = f.get("relative", "r")
    f.done()
    obs = [_shim._object(str(n)) for n in _flatten(args)] or list(_shim._selection())
    if not obs:
        raise RuntimeError("reorder: Nothing selected")
    scene = _scene()
    everything = list(scene.objects)
    outliner_order.number_new(everything)
    order = dict(outliner_order.numbers(everything))
    by_parent = {}
    for ob in obs:
        by_parent.setdefault(ob.parent, []).append(ob)
    for parent, moving in by_parent.items():
        sibs = list(parent.children) if parent is not None else [o for o in everything if o.parent is None]
        sibs.sort(key=lambda o: order.get(o, 0))
        nums = [order.get(o, 0) for o in sibs]
        moving = [o for o in sibs if o in moving]
        if front or back:
            rest = [o for o in sibs if o not in moving]
            sibs = moving + rest if front else rest + moving
        elif rel is not None:
            step = int(rel)
            for ob in (reversed(moving) if step > 0 else moving):
                i = sibs.index(ob)
                j = i + step
                if 0 <= j < len(sibs):          # Maya: a step past either end leaves the node where it is
                    sibs.insert(j, sibs.pop(i))
        for ob, n in zip(sibs, nums):
            ob[outliner_order.ORDER] = n
    return None


__all__ = ["animLayer", "character", "filterCurve", "snapKey", "reorder"]
