# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: ``sound`` and the ``audio`` node (Audio > Import Audio).

Maya's audio node = one Video Sequencer sound strip (what the kit's Audio > Import Audio makes): node name = the file
name without its extension (unique like any Maya node), ``offset`` = the frame the clip is heard from (the strip's
first visible frame, default 0), ``sourceStart`` / ``sourceEnd`` = the part of the clip played, in frames from the
clip's start (the strip's trims), ``length`` = the whole clip in frames at the scene rate, ``endTime`` = offset +
sourceEnd - sourceStart. ``getAttr`` / ``setAttr`` (offset, sourceStart, sourceEnd, filename, mute), ``nodeType``
(audio), ``ls -type audio``, ``objExists`` and ``delete`` work on it. Registered into cmds_shim by ``_extend_shim``.
"""

import os

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

NODE_TYPE = "audio"
_ATTRS = ("offset", "sourceStart", "sourceEnd", "filename", "mute", "endFrame", "order")


def _strips(create=False):
    scene = bpy.context.scene
    if scene.sequence_editor is None:
        if not create:
            return None
        scene.sequence_editor_create()
    from .. import compat
    return compat.strips(scene.sequence_editor)


def audio_nodes():
    """Sound strips in creation order (the Sequencer's order)."""
    strips = _strips()
    return [s for s in strips if s.type == 'SOUND'] if strips is not None else []


def audio_node(name):
    name = str(name).rsplit("|", 1)[-1]
    return next((s for s in audio_nodes() if s.name == name), None)


def _node(name):
    s = audio_node(name)
    if s is None:
        raise ValueError(f"No object matches name: {name}")
    return s


def _length(s):
    return float(s.frame_duration)


def _get(s, attr):
    if attr in ("offset", "o"):
        return float(s.frame_final_start)
    if attr in ("sourceStart", "ss"):
        return float(s.frame_offset_start)
    if attr in ("sourceEnd", "se"):
        return float(s.frame_duration - s.frame_offset_end)
    if attr in ("endFrame", "ef"):
        return float(s.frame_final_end)
    if attr in ("filename", "f"):
        return bpy.path.abspath(s.sound.filepath) if s.sound is not None else ""
    if attr == "mute":
        return bool(s.mute)
    if attr == "order":
        return audio_nodes().index(s)
    return None


def _set_trim(s, offset=None, ss=None, se=None):
    """Maya keeps the offset (first frame heard) when the source range changes."""
    full = s.frame_duration
    keep = float(s.frame_final_start) if offset is None else float(offset)
    if ss is not None:
        s.frame_offset_start = max(0.0, min(float(ss), full))
    if se is not None:
        s.frame_offset_end = max(0.0, full - min(float(se), full))
    s.frame_start = keep - s.frame_offset_start


def _free_channel(strips, start, end):
    used = {}
    for s in strips:
        used.setdefault(s.channel, []).append((s.frame_final_start, s.frame_final_end))
    ch = 1
    while any(a < end and start < b for a, b in used.get(ch, [])):
        ch += 1
    return ch


def _create(path, name=None, offset=0.0):
    from .cmds_nodes import unique_node_name
    path = bpy.path.abspath(str(path))
    if not os.path.isfile(path):
        raise RuntimeError(f"sound: file not found: {path}")
    strips = _strips(create=True)
    base = name or os.path.splitext(os.path.basename(path))[0]
    taken = {s.name for s in strips}
    try:
        from .cmds_nodes import _all_names
        taken |= _all_names()
    except Exception:
        pass
    node = unique_node_name(str(base), taken)
    s = strips.new_sound(node, path, 1, int(round(float(offset))))
    s.name = node
    ch = _free_channel([x for x in strips if x != s], s.frame_final_start, s.frame_final_end)
    if ch != s.channel:
        s.channel = ch
    _set_trim(s, offset=offset)
    return s


def sound(*args, **kwargs):
    """Create (-file, -name, -offset, -sourceStart, -sourceEnd), edit (-e) or query (-q) an audio node."""
    f = _Flags("sound", kwargs)
    query = f.get("query", "q", False)
    edit = f.get("edit", "e", False)
    fname = f.get("file", "f")
    name = f.get("name", "n")
    offset = f.get("offset", "o")
    ss = f.get("sourceStart", "ss")
    se = f.get("sourceEnd", "se")
    length = f.get("length", "l", False)
    end = f.get("endTime", "et", False)
    mute = f.get("mute", "m")
    f.done()
    names = list(_flatten(args))
    if query:
        s = _node(names[0]) if names else (audio_nodes() or [None])[0]
        if s is None:
            raise RuntimeError("sound: no audio node")
        if offset:
            return _get(s, "offset")
        if length:
            return _length(s)
        if end:
            return _get(s, "endFrame")
        if ss:
            return _get(s, "sourceStart")
        if se:
            return _get(s, "sourceEnd")
        if fname:
            return _get(s, "filename")
        if mute:
            return bool(s.mute)
        if name:
            return s.name
        raise TypeError("sound -query needs a flag")
    if edit:
        s = _node(names[0])
        if fname is not None:
            s.sound = bpy.data.sounds.load(bpy.path.abspath(str(fname)), check_existing=True)
        _set_trim(s, offset, ss, se)
        if mute is not None:
            s.mute = bool(mute)
        if name is not None:
            s.name = str(name)
        return s.name
    if fname is None:
        raise RuntimeError("sound: -file is required")
    s = _create(fname, name, offset if offset is not None else 0.0)
    if ss is not None or se is not None:
        _set_trim(s, offset if offset is not None else 0.0, ss, se)
    if mute is not None:
        s.mute = bool(mute)
    return s.name


def _delete_node(s):
    strips = _strips()
    if strips is not None:
        strips.remove(s)


# --- wrappers on the shim's commands ---------------------------------------------------------------------------------

def _plug(text):
    """(strip, attr) for "<audio node>.<attr>" (attr None for the node itself), else None."""
    text = str(text)
    node, _, attr = text.partition(".")
    if bpy.data.objects.get(node.rsplit("|", 1)[-1]) is not None:
        return None
    s = audio_node(node)
    if s is None:
        return None
    return s, (attr or None)


def _wrap_get(old):
    def getAttr(attr, *args, **kwargs):
        hit = _plug(attr)
        if hit is None or hit[1] is None:
            return old(attr, *args, **kwargs)
        value = _get(*hit)
        if value is None:
            raise ValueError(f"getAttr: No attribute '{attr}'")
        return value
    return getAttr


def _wrap_set(old):
    def setAttr(attr, *values, **kwargs):
        hit = _plug(attr)
        if hit is None or hit[1] is None:
            return old(attr, *values, **kwargs)
        s, name = hit
        vals = list(_flatten(values))
        if not vals:
            raise RuntimeError(f"setAttr: no value for '{attr}'")
        v = vals[0]
        if name in ("offset", "o"):
            _set_trim(s, offset=v)
        elif name in ("sourceStart", "ss"):
            _set_trim(s, ss=v)
        elif name in ("sourceEnd", "se"):
            _set_trim(s, se=v)
        elif name == "mute":
            s.mute = bool(v)
        elif name in ("filename", "f"):
            s.sound = bpy.data.sounds.load(bpy.path.abspath(str(v)), check_existing=True)
        else:
            raise RuntimeError(f"setAttr: '{attr}' can't be set")
        return None
    return setAttr


def _types(kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    return [typ] if isinstance(typ, str) else list(typ or [])


def _wrap_ls(old):
    def ls(*args, **kwargs):
        types = _types(kwargs)
        names = [str(n) for n in _flatten(args)]
        if NODE_TYPE in types:
            if kwargs.get("selection", kwargs.get("sl")):
                return []
            out = [s.name for s in audio_nodes() if not names or s.name in names]
            others = [t for t in types if t != NODE_TYPE]
            if others:
                kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
                kw["type"] = others
                out += [n for n in (old(*args, **kw) or []) if n not in out]
            return out
        nodes = [n for n in names if _plug(n) is not None and "." not in n]
        if nodes and not types:
            rest = [n for n in names if n not in nodes]
            return nodes + ((old(*rest, **kwargs) or []) if rest else [])
        return old(*args, **kwargs)
    return ls


def _wrap_type(old):
    def fn(*args, **kwargs):
        names = [str(n) for n in _flatten(args)]
        if len(names) == 1 and "." not in names[0] and _plug(names[0]) is not None:
            isa = kwargs.get("isAType", kwargs.get("isa"))
            if isa is not None:
                return isa in (NODE_TYPE, "dependNode")
            i = kwargs.get("isType", kwargs.get("i"))
            if i is not None:
                return i == NODE_TYPE
            return NODE_TYPE
        return old(*args, **kwargs)
    return fn


def _wrap_exists(old):
    def objExists(name, **kwargs):
        hit = _plug(name)
        if hit is not None:
            return hit[1] is None or hit[1] in _ATTRS
        return old(name, **kwargs)
    return objExists


def _wrap_delete(old):
    def delete(*args, **kwargs):
        names = [n for n in _flatten(args)]
        sounds = [n for n in names if isinstance(n, str) and "." not in n and _plug(n) is not None]
        for n in sounds:
            _delete_node(audio_node(n))
        rest = [n for n in names if n not in sounds]
        if sounds and not rest:
            return None
        return old(*rest, **kwargs)
    return delete


def _extend_shim():
    for name, wrap in (("getAttr", _wrap_get), ("setAttr", _wrap_set), ("ls", _wrap_ls), ("nodeType", _wrap_type),
                       ("objectType", _wrap_type), ("objExists", _wrap_exists), ("delete", _wrap_delete)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)


__all__ = ["sound"]
