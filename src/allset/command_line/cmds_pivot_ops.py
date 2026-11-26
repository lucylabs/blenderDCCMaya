# SPDX-License-Identifier: GPL-3.0-or-later
"""Separate Maya pivots in the cmds look-alike (tag ``pivot``): xform -rotatePivot / -scalePivot / -pivots /
-rotateAxis / -shear / -rotateTranslation / -scaleTranslation / -centerPivots / -centerPivotsOnComponents /
-zeroTransformPivots / -preserve (set and query), move of ``obj.rotatePivot`` / ``obj.scalePivot`` and
-rotatePivotRelative / -scalePivotRelative, rotate / scale -pivot, getAttr / setAttr / setKeyframe of rotatePivot,
scalePivot, rotatePivotTranslate, scalePivotTranslate, rotateAxis, shear and their components.

The attributes live in ``maya_pivots`` (the one module that reads and writes them). Loaded by cmds_shim.py
(``__all__`` are the commands it wraps; ``_extend_shim`` keeps the wrapped ones as registered before it).
"""

import math

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .. import maya_pivots as _piv

_WRAPPED = ("xform", "move", "rotate", "scale", "getAttr", "setAttr", "setKeyframe")
__all__ = list(_WRAPPED)
MEL_PROCS = ()

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _pop(kw, long, short, default=None):
    out = default
    for k in (long, short):
        if k in kw:
            out = kw.pop(k)
    return out


def _has(kw, long, short):
    return any(k in kw for k in (long, short))


def _bu(v):
    return [_shim._to_bu(float(x)) for x in v]


def _ui(v):
    return [_shim._from_bu(float(x)) for x in v]


def _deg_in(v):
    """Angle values given in the scene's angle unit -> degrees."""
    return [math.degrees(_shim._to_rad(float(x))) for x in v]


def _deg_out(v):
    return [_shim._from_rad(math.radians(float(x))) for x in v]


def _world_point(values):
    """Maya world point (UI units, Maya axes) -> Blender axes, BU."""
    return _shim.from_maya(_bu(values))


def _maya_point(p):
    return _ui(_shim.to_maya(p))


def _ui_value(attr, values):
    if attr in _piv.LENGTHS:
        return _ui(values)
    if attr == "rotateAxis":
        return _deg_out(values)
    return [float(x) for x in values]


def _internal_value(attr, values):
    if attr in _piv.LENGTHS:
        return _bu(values)
    if attr == "rotateAxis":
        return _deg_in(values)
    return [float(x) for x in values]


def _three(v):
    vals = [float(x) for x in _shim._flatten([v])]
    if len(vals) != 3:
        raise ValueError(f"Expected 3 values, got {len(vals)}")
    return vals


# --- xform ---------------------------------------------------------------------------------------------------------

_QUERY = (("rotatePivot", "rp"), ("scalePivot", "sp"), ("pivots", "piv"), ("rotateAxis", "ra"), ("shear", "sh"),
          ("rotateTranslation", "rt"), ("scaleTranslation", "st"))
_EDIT = (("rotatePivot", "rp"), ("scalePivot", "sp"), ("pivots", "piv"), ("rotateAxis", "ra"), ("shear", "sh"),
         ("rotateTranslation", "rt"), ("scaleTranslation", "st"), ("centerPivots", "cp"),
         ("centerPivotsOnComponents", "cpc"), ("zeroTransformPivots", "ztp"))


def _query(ob, flag, ws, os_=False):
    bpy.context.view_layer.update()
    if flag in ("rp", "sp", "piv"):
        if ws:
            rp = _maya_point(_piv.world_rotate_pivot(ob))
            sp = _maya_point(_piv.world_scale_pivot(ob))
        else:
            # -os: the object-space point under the rotate pivot; no flag: the attribute (Maya 2027, parity 3307)
            rp = _ui(_piv.rotate_pivot_object(ob) if os_ else _piv.get(ob, "rotatePivot"))
            sp = _ui(_piv.get(ob, "scalePivot"))
        return rp if flag == "rp" else sp if flag == "sp" else sp + rp      # Maya: -piv = scale pivot, then rotate
    if flag == "ra":
        return _deg_out(_piv.get(ob, "rotateAxis"))
    if flag == "sh":
        return list(_piv.get(ob, "shear"))
    if flag == "rt":
        return _ui(_piv.get(ob, "rotatePivotTranslate"))
    return _ui(_piv.get(ob, "scalePivotTranslate"))


def xform(*args, **kwargs):
    kw = dict(kwargs)
    if kw.get("query") or kw.get("q"):
        for long, short in _QUERY:
            if kw.get(long) or kw.get(short):
                ws = bool(kw.get("worldSpace") or kw.get("ws"))
                return _query(_shim._objects(args)[0], short, ws, bool(kw.get("objectSpace") or kw.get("os")))
        return _BASE["xform"](*args, **kwargs)
    if not any(_has(kw, long, short) for long, short in _EDIT):
        out = _BASE["xform"](*args, **kwargs)
        _follow(args)
        return out
    mine = {short: _pop(kw, long, short) for long, short in _EDIT}
    ws = bool(kw.get("worldSpace") or kw.get("ws"))
    relative = bool(kw.get("relative") or kw.get("r"))
    p = kw.get("preserve", kw.get("p"))
    preserve = True if p is None else bool(p)
    base_flags = {k for k in kw if k not in ("worldSpace", "ws", "objectSpace", "os", "relative", "r", "absolute", "a",
                                            "euler", "eu", "preserve", "p")}
    if base_flags:
        _BASE["xform"](*args, **kw)
    obs = _shim._objects(args)
    bpy.context.view_layer.update()
    for ob in obs:
        if mine["ra"] is not None:
            ra = _deg_in(_three(mine["ra"]))
            if relative:
                ra = [a + b for a, b in zip(_piv.get(ob, "rotateAxis"), ra)]
            _piv.set(ob, preserve=preserve, rotateAxis=ra)
        if mine["sh"] is not None:
            sh = _three(mine["sh"])
            if relative:
                sh = [a + b for a, b in zip(_piv.get(ob, "shear"), sh)]
            _piv.set(ob, shear=sh)
        for flag, attr in (("rt", "rotatePivotTranslate"), ("st", "scalePivotTranslate")):
            if mine[flag] is not None:
                v = _bu(_three(mine[flag]))
                if relative:
                    v = [a + b for a, b in zip(_piv.get(ob, attr), v)]
                _piv.set(ob, **{attr: v})
        for flag, which in (("piv", "both"), ("rp", "rp"), ("sp", "sp")):
            if mine[flag] is None:
                continue
            v = _three(mine[flag])
            if ws:
                _piv.set_pivots(ob, _world_point(v), which, world=True, relative=relative, preserve=preserve)
            else:
                _piv.set_pivots(ob, _shim.from_maya(_bu(v)), which, world=False, relative=relative,
                                preserve=preserve, object_space=bool(kw.get("objectSpace") or kw.get("os")))
            bpy.context.view_layer.update()
        if mine["cp"] or mine["cpc"]:
            from ..operators import freeze
            bpy.context.view_layer.update()
            c = freeze.local_center(ob)
            if c is not None:
                _piv.center(ob, c)
        if mine["ztp"]:
            _piv.zero(ob)
        bpy.context.view_layer.update()
    return None


def _follow(args):
    """Model objects whose pivot term needs a re-sync after their channels changed (mirrored, rotateAxis / shear)."""
    try:
        obs = _shim._objects(args)
    except (RuntimeError, ValueError, KeyError):
        return
    for ob in obs:
        if isinstance(ob, bpy.types.Object):
            _piv.follow(ob)


# --- move / rotate / scale -----------------------------------------------------------------------------------------

_PIVOT_PLUGS = {"rotatePivot": "rp", "rp": "rp", "scalePivot": "sp", "sp": "sp"}


def move(*args, **kwargs):
    kw = dict(kwargs)
    rpr = _pop(kw, "rotatePivotRelative", "rpr", False)
    spr = _pop(kw, "scalePivotRelative", "spr", False)
    flat = list(_shim._flatten(args))
    plugs = [a for a in flat if isinstance(a, str) and "." in a and a.split(".", 1)[1] in _PIVOT_PLUGS]
    if not plugs and not (rpr or spr):
        out = _BASE["move"](*args, **kwargs)
        _follow([a for a in flat if isinstance(a, str)])
        return out
    values, names = _shim._split_values(flat)
    relative = bool(kw.get("relative") or kw.get("r"))
    point = _world_point(values)
    if plugs:
        which = {}
        for plug in plugs:
            node, attr = plug.split(".", 1)
            ob = _shim._object(node)
            which.setdefault(ob, set()).add(_PIVOT_PLUGS[attr])
        for ob, kinds in which.items():
            kind = "both" if kinds == {"rp", "sp"} else kinds.pop()
            bpy.context.view_layer.update()
            _piv.set_pivots(ob, point, kind, world=True, relative=relative)
        rest = [n for n in names if n not in plugs]
        if rest:
            _BASE["move"](*values, rest, **kw)
        return None
    for ob in _shim._objects(names):
        bpy.context.view_layer.update()
        here = _piv.world_rotate_pivot(ob) if rpr else _piv.world_scale_pivot(ob)
        delta = point if relative else point - here
        _BASE["move"](*_maya_point(delta), ob.name, relative=True, worldSpace=True)
    return None


def _turn(cmd, about):
    def command(*args, **kwargs):
        kw = dict(kwargs)
        pivot = _pop(kw, "pivot", "p")
        flat = list(_shim._flatten(args))
        if pivot is None:
            out = _BASE[cmd](*args, **kwargs)
            _follow([a for a in flat if isinstance(a, str)])
            return out
        values, names = _shim._split_values(flat)
        point = _world_point(_three(pivot))
        for ob in _shim._objects(names):
            bpy.context.view_layer.update()
            about(ob, point, lambda ob=ob: _BASE[cmd](*values, ob.name, **kw))
        return None
    command.__name__ = cmd
    return command


rotate = _turn("rotate", _piv.rotate_about)
scale = _turn("scale", _piv.scale_about)


# --- attributes ----------------------------------------------------------------------------------------------------

def _plug(arg):
    """(object, compound attribute, index or None) for a pivot plug, else None."""
    if not isinstance(arg, str) or "." not in arg:
        return None
    node, name = arg.split(".", 1)
    r = _piv.resolve(name)
    if r is None:
        return None
    ob = bpy.data.objects.get(node.rsplit("|", 1)[-1])
    if ob is None:
        return None
    return ob, r[0], r[1]


def _value_at(ob, attr, frame):
    from .. import compat
    path = '["%s"]' % _piv.prop_name(attr)
    cur = list(_piv.get(ob, attr))
    for fc in compat.id_fcurves(ob):
        if fc.data_path == path and 0 <= fc.array_index < 3:
            cur[fc.array_index] = fc.evaluate(frame)
    return cur


def getAttr(*args, **kwargs):
    hit = _plug(args[0]) if args else None
    if hit is None:
        return _BASE["getAttr"](*args, **kwargs)
    ob, attr, index = hit
    kw = dict(kwargs)
    if kw.get("type") or kw.get("typ"):
        if index is None:
            return "double3"
        return "doubleLinear" if attr in _piv.LENGTHS else "doubleAngle" if attr == "rotateAxis" else "double"
    for long, short in (("lock", "l"), ("keyable", "k"), ("channelBox", "cb")):
        if kw.get(long) or kw.get(short):
            return False
    time = _pop(kw, "time", "t")
    if time is not None:
        vals = _value_at(ob, attr, float(time))
    else:
        vals = _piv.get(ob, attr)
    vals = _ui_value(attr, vals)
    return [tuple(vals)] if index is None else vals[index]


def setAttr(*args, **kwargs):
    hit = _plug(args[0]) if args else None
    if hit is None:
        out = _BASE["setAttr"](*args, **kwargs)
        if args and isinstance(args[0], str) and "." in args[0]:
            _follow([args[0].split(".", 1)[0]])
        return out
    ob, attr, index = hit
    values = [float(x) for x in _shim._flatten(args[1:]) if not isinstance(x, str)]
    if not values:
        return None             # -lock / -keyable on a pivot attribute: nothing the kit keeps
    if index is None:
        if len(values) != 3:
            raise ValueError(f"setAttr {args[0]}: expected 3 value(s), got {len(values)}")
        _piv.set(ob, **{attr: _internal_value(attr, values)})
    else:
        _piv.set_component(ob, attr, index, _internal_value(attr, values)[0])
    bpy.context.view_layer.update()
    return None


def setKeyframe(*args, **kwargs):
    kw = dict(kwargs)
    at = kw.get("attribute", kw.get("at"))
    flat = list(_shim._flatten(args))
    targets, rest_plugs = [], []
    for a in flat:
        hit = _plug(a)
        if hit is not None:
            targets.append(hit)
        else:
            rest_plugs.append(a)
    rest_at = None
    if at is not None:
        ats = [at] if isinstance(at, str) else list(_shim._flatten([at]))
        mine = [a for a in ats if _piv.resolve(a) is not None]
        if mine:
            obs = _shim._objects([p for p in rest_plugs if isinstance(p, str) and "." not in p])
            for ob in obs:
                for a in mine:
                    attr, index = _piv.resolve(a)
                    targets.append((ob, attr, index))
            rest_at = [a for a in ats if a not in mine]
    if not targets:
        return _BASE["setKeyframe"](*args, **kwargs)
    times = _pop(kw, "time", "t")
    value = _pop(kw, "value", "v")
    frames = [float(x) for x in _shim._flatten([times])] if times is not None else [None]
    count = 0
    for ob, attr, index in targets:
        v = None if value is None else _internal_value(attr, [float(value)])[0]
        for fr in frames:
            _piv.key(ob, attr, index, fr, v)
            count += 1 if index is not None else 3
    if rest_at:
        kw2 = {k: x for k, x in kwargs.items() if k not in ("attribute", "at")}
        count += _BASE["setKeyframe"](*[p for p in rest_plugs], attribute=rest_at, **kw2) or 0
    elif at is None and rest_plugs and any(isinstance(p, str) and "." in p for p in rest_plugs):
        count += _BASE["setKeyframe"](*rest_plugs, **kwargs) or 0
    return count
