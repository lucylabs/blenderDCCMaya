# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: key navigation and muting (Playback > Next / Previous Key, Channel Box > Mute).

- findKeyframe: -which next / previous / first / last over the keys of the named (or selected) objects, -attribute
  limits the channels, -time is where to look from (default: the current time). Like Maya it doesn't wrap: next from
  the last key (or previous from the first) gives that key.
- mute: Maya puts a ``mute`` node (``mute_<node>_<attr>``) between the curve and the attribute; the channel holds the
  value it had when muted. The kit mutes the channel's F-curve (Blender keeps the property where it was), the same as
  Channel Box > Mute Selected; ``mute -q`` = muted (False when animated but not muted, None without a curve);
  ``ls -type mute`` lists the mute "nodes"; ``-disable`` unmutes.
- listConnections on a keyed attribute (source side) lists its animCurve, as Maya does (a transform channel the
  Alembic import keyed: the file's AlembicNode, which drives it in Maya).
Registered into cmds_shim by ``_extend_shim``.
"""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _cb
from .cmds_anim import EPS, _targets, _times, long_attr


# --- findKeyframe ----------------------------------------------------------------------------------------------------

def findKeyframe(*args, **kwargs):
    f = _Flags("findKeyframe", kwargs)
    which = f.get("which", "w", "next")
    t = f.get("time", "t")
    at = f.get("attribute", "at")
    f.get("curve", "c", False)
    f.get("timeSlider", "ts", False)
    f.get("hierarchy", "hi", "none")
    f.get("shape", "s", True)
    f.get("controlPoints", "cp", False)
    f.get("float", "f")
    f.get("animation", "an", "objects")
    f.done()
    if which not in ("next", "previous", "first", "last"):
        raise ValueError(f"findKeyframe: -which must be next, previous, first or last, not '{which}'")
    cb = _cb()
    try:
        groups = _targets(args, at, "animated")
    except RuntimeError:
        return None                       # nothing selected: no keys
    times = sorted({kp.co.x for ob, keys in groups for k in keys
                    for fc in [cb.fcurve(ob, k)] if fc is not None for kp in fc.keyframe_points})
    if not times:
        return None
    if which == "first":
        return float(times[0])
    if which == "last":
        return float(times[-1])
    scene = bpy.context.scene
    ts = _times(t)
    now = ts[0] if ts else scene.frame_current + scene.frame_subframe
    if which == "next":
        return float(next((x for x in times if x > now + EPS), times[-1]))
    return float(next((x for x in reversed(times) if x < now - EPS), times[0]))


# --- mute ------------------------------------------------------------------------------------------------------------

def _plug(text):
    text = str(text)
    if "." not in text.rsplit("|", 1)[-1]:
        return _shim._object(text), None
    ob, attr = _shim._split_attr(text)
    keys = _shim.channel_keys(ob, attr)
    if keys is None:
        raise ValueError(f"No attribute '{attr}' on {ob.name}")
    return ob, keys


def _channel_curves(ob, key):
    from ..ui import cb_values
    return cb_values.channel_fcurves(ob, key)


def mute_name(ob, key):
    return f"mute_{ob.name}_{long_attr(key)}"


def mute(*args, **kwargs):
    f = _Flags("mute", kwargs)
    query = f.get("query", "q", False)
    disable = f.get("disable", "d", False)
    f.get("force", "f", False)
    f.done()
    plugs = list(_flatten(args)) or [o.name for o in _shim._selection()]
    if not plugs:
        raise RuntimeError("mute: name an attribute or select an object")
    if query:
        ob, keys = _plug(plugs[0])
        keys = keys if keys is not None else [k for k in _all_animated(ob)]
        fcs = [fc for k in keys for fc in _channel_curves(ob, k)]
        return bool(all(fc.mute for fc in fcs)) if fcs else None
    out = []
    for p in plugs:
        ob, keys = _plug(p)
        keys = keys if keys is not None else _all_animated(ob)
        for key in keys:
            fcs = _channel_curves(ob, key)
            if not fcs:
                continue
            for fc in fcs:
                fc.mute = not disable           # what Channel Box > Mute Selected does
            out.append(mute_name(ob, key))
    for ob in {_plug(p)[0] for p in plugs}:
        ob.update_tag()
    return None if disable else out


def _all_animated(ob):
    from .cmds_anim import _all_keys
    return [k for k in _all_keys(ob) if _cb().fcurve(ob, k) is not None]


def mute_nodes():
    out = []
    for ob in bpy.context.scene.objects:
        if getattr(ob, "animation_data", None) is None:
            continue
        for key in _all_animated(ob):
            fcs = _channel_curves(ob, key)
            if fcs and all(fc.mute for fc in fcs):
                out.append(mute_name(ob, key))
    return out


# --- wrappers on the shim's commands ---------------------------------------------------------------------------------

def _get(kwargs, long, short):
    for k in (long, short):
        if k in kwargs:
            return kwargs[k]
    return None


def _wrap_ls(old):
    def ls(*args, **kwargs):
        typ = _get(kwargs, "type", "typ")
        if typ == "mute" and not args:
            return mute_nodes()
        return old(*args, **kwargs)
    return ls


def _wrap_list_connections(old):
    def listConnections(*args, **kwargs):
        res = old(*args, **kwargs)
        if res:
            return res
        names = [str(a) for a in _flatten(args)]
        dest = _get(kwargs, "destination", "d")
        src = _get(kwargs, "source", "s")
        if (len(names) != 1 or "." not in names[0].rsplit("|", 1)[-1] or (src is not None and not src)
                or _get(kwargs, "type", "t") is not None or _get(kwargs, "plugs", "p")
                or (dest and src is None)):
            return res
        try:
            ob, keys = _plug(names[0])
        except (ValueError, RuntimeError, KeyError):
            return res
        cb = _cb()
        from .cmds_anim import curve_name
        from ..operators.file_io_import import ALEMBIC_NODE
        cache = ob.get(ALEMBIC_NODE)
        out = []
        for k in keys or []:
            fc = cb.fcurve(ob, k)
            if fc is not None and len(fc.keyframe_points):
                if fc.mute:
                    out.append(mute_name(ob, k))
                elif isinstance(cache, str) and k[:1] in "trs" and cache not in out:
                    out.append(cache)          # Maya: an imported Alembic cache drives the channel
                elif not isinstance(cache, str) or k[:1] not in "trs":
                    out.append(curve_name(ob, k))
        return out or res
    return listConnections


def _extend_shim():
    """Wrap ls (-type mute) and listConnections (a keyed attribute's animCurve) once cmds_shim has loaded."""
    for name, wrap in (("ls", _wrap_ls), ("listConnections", _wrap_list_connections)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["findKeyframe", "mute"]
