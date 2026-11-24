# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: user-defined attributes beyond double / long / bool / string. Extends the shim's
``addAttr`` / ``getAttr`` / ``setAttr`` / ``objExists`` and adds ``listAttr``.

- ``addAttr -at enum -en "low:mid:high"``: an integer custom property (0 .. n-1) whose labels are kept in the
  object's attribute notes; ``getAttr -asString`` gives the label.
- ``addAttr -at double3`` (or float3 / long3 ...) with ``-p <parent>`` children: the parent is a note, each child a
  float custom property (a Channel Box extra attribute); ``getAttr`` / ``setAttr`` on the parent read / write the
  three children like Maya's compound.
- ``addAttr -dt double3`` / ``float3`` / ``stringArray``: a typed attribute (no Channel Box row), set with
  ``setAttr -type double3 x y z``.
- ``addAttr -q`` (``-dv``, ``-min``, ``-max``, ``-en``, ``-at``, ``-ex``, ``-k``) and ``-e`` (``-dv``, ``-min``,
  ``-max``, ``-en``, ``-k``).
- ``listAttr`` with ``-k`` / ``-cb`` / ``-ud`` / ``-l`` / ``-u`` / ``-s`` / ``-v`` in Maya's order (visibility,
  translate, rotate, scale, then the user-defined attributes in the order they were added).
- ``getAttr <mesh>.opposite``: False (the kit keeps the shape's winding the way the normals show).

The notes live in the hidden ID property ``_allset_attrs`` ({name: {"type": ..., ...}}); the Channel Box ignores
names starting with "_"."""

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

META = "_allset_attrs"
_COMPOUND3 = {"double3": "double", "float3": "float", "long3": "long", "short3": "short"}
_TYPED_ARRAYS = {"double3", "float3", "long3", "short3", "doubleArray", "floatArray", "Int32Array", "stringArray",
                 "matrix", "vectorArray"}


# --- notes ---------------------------------------------------------------------------------------------------------

def meta(ob):
    m = ob.get(META)
    return {k: dict(v) for k, v in m.to_dict().items()} if m is not None else {}


def set_meta(ob, data):
    ob[META] = data


def info(ob, name):
    """The note of user attribute ``name`` (None for a plain double / long / bool / string one)."""
    return meta(ob).get(name)


def children_of(ob, name):
    i = info(ob, name)
    return list(i.get("children", ())) if i else []


def _split(attr):
    text = str(attr)
    if "." not in text.rsplit("|", 1)[-1]:
        return None, None
    node, name = text.rsplit("|", 1)[-1].split(".", 1)
    try:
        ob = _shim._object(node)
    except (ValueError, RuntimeError):
        return None, None
    return ob, name


# --- addAttr -------------------------------------------------------------------------------------------------------

def addAttr(*args, **kwargs):
    """Maya ``addAttr``: enum, compound double3 (``-p`` children), typed double3 / arrays, ``-q`` / ``-e``; double /
    long / bool / string go on to the shim's own command."""
    kw = dict(kwargs)
    query = kw.pop("query", kw.pop("q", False))
    edit = kw.pop("edit", kw.pop("e", False))
    names = list(_flatten(args))
    if query:
        return _query(names, kw)
    if edit:
        return _edit(names, kw)
    f = _Flags("addAttr", dict(kw))
    long = f.get("longName", "ln")
    at = f.get("attributeType", "at")
    dt = f.get("dataType", "dt")
    enum = f.get("enumName", "en")
    parent = f.get("parent", "p")
    f.get("numberOfChildren", "nc")
    f.get("usedAsColor", "uac")
    f.get("niceName", "nn")
    f.get("shortName", "sn")
    f.get("defaultValue", "dv")
    f.get("minValue", "min")
    f.get("maxValue", "max")
    f.get("softMinValue", "smn")
    f.get("softMaxValue", "smx")
    f.get("keyable", "k", False)
    f.get("hidden", "h")
    f.get("multi", "m")
    f.get("storable", "s")
    f.get("readable", "r")
    f.get("writable", "w")
    f.get("cachedInternally", "ci")
    obs = _shim._objects(names)
    plain = {k: v for k, v in kw.items() if k not in ("enumName", "en", "parent", "p", "numberOfChildren", "nc",
                                                       "usedAsColor", "uac", "softMinValue", "smn", "softMaxValue",
                                                       "smx", "multi", "m", "storable", "s", "readable", "r",
                                                       "writable", "w", "cachedInternally", "ci")}
    if at in _COMPOUND3:
        for ob in obs:
            _taken(ob, long)
            data = meta(ob)
            data[long] = {"type": at, "children": []}
            set_meta(ob, data)
        return None
    if dt in _TYPED_ARRAYS:
        for ob in obs:
            _taken(ob, long)
            ob[long] = [] if "Array" in dt else ([""] if dt == "stringArray" else [0.0] * (16 if dt == "matrix" else 3))
            data = meta(ob)
            data[long] = {"type": "typed", "dataType": dt}
            set_meta(ob, data)
        return None
    if at == "enum":
        labels = str(enum or "").split(":") if enum else ["green", "blue"]   # Maya's default enum names
        labels = [x.split("=", 1)[0] for x in labels]
        plain = {k: v for k, v in plain.items() if k not in ("attributeType", "at")}
        plain["attributeType"] = "long"
        plain.setdefault("minValue", 0)
        plain.setdefault("maxValue", len(labels) - 1)
        _ORIG["addAttr"](*names, **plain)
        for ob in obs:
            data = meta(ob)
            data[long] = {"type": "enum", "enum": ":".join(labels)}
            set_meta(ob, data)
        return None
    if parent is not None:
        for ob in obs:
            data = meta(ob)
            par = data.get(parent)
            if par is None or "children" not in par:
                raise RuntimeError(f"addAttr: '{parent}' is not a compound attribute of {ob.name}")
            at = at or _COMPOUND3.get(par["type"], "double")
            plain = {k: v for k, v in plain.items() if k not in ("attributeType", "at")}
            _ORIG["addAttr"](ob.name, attributeType=at, **plain)
            data = meta(ob)
            data[parent]["children"] = list(data[parent]["children"]) + [long]
            data[long] = {"type": at, "parent": parent}
            set_meta(ob, data)
        return None
    return _ORIG["addAttr"](*names, **kw)


def _taken(ob, long):
    if not long:
        raise RuntimeError("addAttr: a long name (ln) is needed")
    if long in ob.keys() or long in meta(ob):
        raise RuntimeError(f"Found a duplicate attribute name '{long}' on {ob.name}")


def _query(names, kw):
    """addAttr -q <node.attr> -dv / -min / -max / -en / -at / -dt / -ex / -k / -nc / -p / -ln / -sn / -nn."""
    if len(names) != 1:
        raise RuntimeError("addAttr -q: give one node.attribute")
    ob, name = _split(names[0])
    if ob is None:
        node = kw.pop("longName", kw.pop("ln", None))
        ob, name = _shim._object(names[0]), node
    flags = [k for k, v in kw.items() if v]
    exists = name in ob.keys() and not name.startswith("_") or name in meta(ob)
    if any(k in ("exists", "ex") for k in flags):
        return bool(exists)
    if not exists:
        raise RuntimeError(f"addAttr: '{ob.name}.{name}' is not a user-defined attribute")
    note = info(ob, name) or {}
    from ..operators import rig_tools
    for k in flags:
        if k in ("defaultValue", "dv", "minValue", "min", "maxValue", "max", "hasMinValue", "hnv", "hasMaxValue",
                 "hxv"):
            if name not in ob.keys() or isinstance(ob[name], str):
                return 0.0 if k in ("defaultValue", "dv") else None
            kind, use_min, lo, use_max, hi, dv = rig_tools.limits(ob, name)
            if k in ("hasMinValue", "hnv"):
                return bool(use_min)
            if k in ("hasMaxValue", "hxv"):
                return bool(use_max)
            if k in ("defaultValue", "dv"):
                return float(dv)
            return float(lo if k in ("minValue", "min") else hi)
        if k in ("enumName", "en"):
            return note.get("enum")
        if k in ("attributeType", "at"):
            if note.get("type") == "typed":
                return "typed"
            if note.get("type"):
                return note["type"]
            v = ob[name]
            return "typed" if isinstance(v, str) else "bool" if isinstance(v, bool) else \
                "long" if isinstance(v, int) else "double"
        if k in ("dataType", "dt"):
            if note.get("type") == "typed":
                return [note["dataType"]]
            return ["string"] if isinstance(ob.get(name), str) else None
        if k in ("keyable", "k"):
            return name in ob.keys() and _shim._keyable(ob, _shim._cb().CUSTOM_PREFIX + name)
        if k in ("numberOfChildren", "nc"):
            return len(note.get("children", ()))
        if k in ("parent", "p"):
            return note.get("parent", name)
        if k in ("longName", "ln", "shortName", "sn"):
            return name
        if k in ("niceName", "nn"):
            from .cmds_attributes import nice_name
            return nice_name(name)
        if k in ("usedAsColor", "uac", "multi", "m", "hidden", "h"):
            return False
    raise RuntimeError("addAttr -q: give a query flag (dv, min, max, en, at, ex, k ...)")


def _edit(names, kw):
    """addAttr -e <node.attr> -dv / -min / -max / -hnv / -hxv / -en / -k."""
    from ..operators import rig_tools
    for n in names:
        ob, name = _split(n)
        if ob is None:
            ob, name = _shim._object(n), kw.get("longName", kw.get("ln"))
        f = _Flags("addAttr", dict(kw))
        f.get("longName", "ln")
        dv = f.get("defaultValue", "dv")
        lo = f.get("minValue", "min")
        hi = f.get("maxValue", "max")
        has_lo = f.get("hasMinValue", "hnv")
        has_hi = f.get("hasMaxValue", "hxv")
        enum = f.get("enumName", "en")
        keyable = f.get("keyable", "k")
        f.get("niceName", "nn")
        f.get("softMinValue", "smn")
        f.get("softMaxValue", "smx")
        f.done()
        if name not in ob.keys() and name not in meta(ob):
            raise RuntimeError(f"addAttr -e: '{ob.name}.{name}' is not a user-defined attribute")
        if enum is not None:
            data = meta(ob)
            labels = [x.split("=", 1)[0] for x in str(enum).split(":")]
            data.setdefault(name, {"type": "enum"})["enum"] = ":".join(labels)
            set_meta(ob, data)
            hi, has_hi, lo, has_lo = len(labels) - 1, True, 0, True
        if name in ob.keys() and not isinstance(ob[name], (str, list)) and not hasattr(ob[name], "to_list"):
            kind, use_min, cur_lo, use_max, cur_hi, cur_dv = rig_tools.limits(ob, name)
            use_min = bool(has_lo) if has_lo is not None else (use_min or lo is not None)
            use_max = bool(has_hi) if has_hi is not None else (use_max or hi is not None)
            rig_tools.set_limits(ob, name, kind, use_min, cur_lo if lo is None else lo, use_max,
                                 cur_hi if hi is None else hi, cur_dv if dv is None else dv)
            if keyable is not None:
                _shim._set_channel_state(ob, _shim._cb().CUSTOM_PREFIX + name, bool(keyable))
    return None


# --- getAttr / setAttr ---------------------------------------------------------------------------------------------

def getAttr(attr, **kwargs):
    """Enum labels (``-asString``), compound / typed double3, ``.opposite``; the rest is the shim's."""
    ob, name = _split(attr)
    note = info(ob, name) if ob is not None else None
    typ = kwargs.get("type", kwargs.get("typ", False))
    if note is None:
        if ob is not None and name in ("opposite", "op") and ob.type == 'MESH' and name not in ob.keys():
            return "bool" if typ else False
        if ob is not None and ob.type == 'CURVE' and name not in ob.keys():
            value = curve_attr(ob, name, typ)
            if value is not None:
                return value
        if ob is not None and ob.type == 'LIGHT' and name in LIGHT_ATTRS:
            return LIGHT_ATTRS[name][2] if typ else LIGHT_ATTRS[name][0](ob.data)
        return _ORIG["getAttr"](attr, **kwargs)
    if "children" in note:
        if typ:
            return note["type"]
        if kwargs.get("keyable") or kwargs.get("k") or kwargs.get("lock") or kwargs.get("l"):
            return False
        return [tuple(_ORIG["getAttr"](f"{ob.name}.{c}") for c in note["children"])]
    if note.get("type") == "typed":
        if typ:
            return note["dataType"]
        v = ob[name]
        v = list(v.to_list() if hasattr(v, "to_list") else v)
        return [tuple(v)] if note["dataType"] in _COMPOUND3 else v
    if note.get("type") == "enum":
        if typ:
            return "enum"
        kw = {k: v for k, v in kwargs.items() if k != "asString"}
        value = _ORIG["getAttr"](attr, **kw)
        if kwargs.get("asString") and isinstance(value, int):
            labels = note.get("enum", "").split(":")
            return labels[value] if 0 <= value < len(labels) else ""
        return value
    kw = {k: v for k, v in kwargs.items() if k != "asString"}
    return _ORIG["getAttr"](attr, **kw)


def _curve_cvs(sp):
    if sp.type == 'BEZIER':
        pts = []
        for j, b in enumerate(sp.bezier_points):
            if j > 0:
                pts.append(b.handle_left)
            pts.append(b.co)
            if j < len(sp.bezier_points) - 1:
                pts.append(b.handle_right)
        return [tuple(p) for p in pts]
    return [tuple(p.co[:3]) for p in sp.points]


def curve_attr(ob, name, typ=False):
    """A NURBS curve shape's degree / spans / form / cv[i] (object space, Maya units and axes), or None."""
    import re
    if not ob.data.splines:
        return None
    sp = ob.data.splines[0]
    deg = 3 if sp.type == 'BEZIER' else 1 if sp.type == 'POLY' else sp.order_u - 1
    cvs = _curve_cvs(sp)
    if name in ("degree", "d"):
        return "long" if typ else deg
    if name in ("spans", "sp"):
        return "long" if typ else (len(sp.bezier_points) - 1 if sp.type == 'BEZIER' else
                                   len(cvs) if sp.use_cyclic_u else len(cvs) - deg)
    if name in ("form", "f"):
        return "enum" if typ else (2 if sp.use_cyclic_u else 0)
    m = re.fullmatch(r"(?:cv|controlPoints)\[(\*|\d+)(?::(\d+))?\]", name)
    if m is None:
        return None
    if typ:
        return "double3"
    ids = range(len(cvs)) if m.group(1) == "*" else range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)
    out = []
    for i in ids:
        if not 0 <= i < len(cvs):
            raise ValueError(f"No attribute '{name}' on {ob.name}")
        out.append([_shim._from_bu(v) for v in _shim.to_maya(cvs[i])])
    return out if m.group(1) == "*" or m.group(2) else [tuple(out[0])]


def setAttr(attr, *values, **kwargs):
    """Compound / typed double3 and enum labels; the rest is the shim's."""
    ob, name = _split(attr)
    note = info(ob, name) if ob is not None else None
    if note is None:
        if ob is not None and ob.type == 'LIGHT' and name in LIGHT_ATTRS and values:
            vals = list(_flatten(values))
            LIGHT_ATTRS[name][1](ob.data, vals if len(vals) > 1 else vals[0])
            return None
        return _ORIG["setAttr"](attr, *values, **kwargs)
    vals = list(_flatten(values))
    if "children" in note:
        kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
        if not vals:
            for c in note["children"]:
                _ORIG["setAttr"](f"{ob.name}.{c}", **kw)
            return None
        if len(vals) != len(note["children"]):
            raise ValueError(f"setAttr {attr}: expected {len(note['children'])} value(s), got {len(vals)}")
        for c, v in zip(note["children"], vals):
            _ORIG["setAttr"](f"{ob.name}.{c}", v, **kw)
        return None
    if note.get("type") == "typed":
        dt = note["dataType"]
        if dt == "stringArray":
            ob[name] = [str(v) for v in (vals[1:] if vals and isinstance(vals[0], int) else vals)]
        elif dt in _COMPOUND3 or dt == "matrix":
            ob[name] = [float(v) for v in vals]
        else:
            ob[name] = [float(v) for v in (vals[1:] if vals and len(vals) == int(vals[0]) + 1 else vals)]
        return None
    if note.get("type") == "enum" and vals and isinstance(vals[0], str):
        labels = note.get("enum", "").split(":")
        if vals[0] in labels:
            vals = [labels.index(vals[0])]
        kw = {k: v for k, v in kwargs.items() if k not in ("type", "typ")}
        return _ORIG["setAttr"](attr, *vals, **kw)
    return _ORIG["setAttr"](attr, *values, **kwargs)


def objExists(name, **kwargs):
    if _ORIG["objExists"](name, **kwargs):
        return True
    ob, attr = _split(name)
    return ob is not None and attr in meta(ob)


# --- light shape attributes ---------------------------------------------------------------------------------------
# Maya light shape attributes Blender keeps differently (operators/lights.py for colour / cone / penumbra); decay rate,
# dropoff and ambient shade have no Blender counterpart and are kept as notes on the light.

def _note_get(key, default):
    def get(light):
        v = light.get(key)
        return default if v is None else v
    return get


def _note_set(key, cast):
    def set_(light, v):
        light[key] = cast(v)
    return set_


def _cone_get(i):
    def get(light):
        from ..operators import lights
        return lights.cone_penumbra(light)[i] if light.type == 'SPOT' else (40.0, 0.0)[i]
    return get


def _cone_set(i):
    def set_(light, v):
        from ..operators import lights
        if light.type == 'SPOT':
            lights.set_cone_penumbra(light, **{("cone", "penumbra")[i]: float(v)})
    return set_


def _color_set(light, v):
    light.color = tuple(max(0.0, float(c)) for c in v)


def _channel_set(i):
    def set_(light, v):
        light.color[i] = max(0.0, float(v))
    return set_


def _factor(attr):
    def get(light):
        return getattr(light, attr, 1.0) > 0.0

    def set_(light, v):
        setattr(light, attr, 1.0 if v else 0.0)
    return get, set_


LIGHT_ATTRS = {
    "color": (lambda li: [tuple(li.color)], _color_set, "float3"),
    "cl": (lambda li: [tuple(li.color)], _color_set, "float3"),
    "colorR": (lambda li: li.color[0], _channel_set(0), "float"),
    "colorG": (lambda li: li.color[1], _channel_set(1), "float"),
    "colorB": (lambda li: li.color[2], _channel_set(2), "float"),
    "coneAngle": (_cone_get(0), _cone_set(0), "doubleAngle"),
    "ca": (_cone_get(0), _cone_set(0), "doubleAngle"),
    "penumbraAngle": (_cone_get(1), _cone_set(1), "doubleAngle"),
    "pa": (_cone_get(1), _cone_set(1), "doubleAngle"),
    "dropoff": (_note_get("allset_dropoff", 0.0), _note_set("allset_dropoff", float), "double"),
    "dro": (_note_get("allset_dropoff", 0.0), _note_set("allset_dropoff", float), "double"),
    "decayRate": (_note_get("allset_decay_rate", 0), _note_set("allset_decay_rate", int), "enum"),
    "de": (_note_get("allset_decay_rate", 0), _note_set("allset_decay_rate", int), "enum"),
    "ambientShade": (_note_get("allset_ambient_shade", 0.45), _note_set("allset_ambient_shade", float), "float"),
    "emitDiffuse": (*_factor("diffuse_factor"), "bool"),
    "emitSpecular": (*_factor("specular_factor"), "bool"),
    "useRayTraceShadows": (lambda li: bool(li.use_shadow), lambda li, v: setattr(li, "use_shadow", bool(v)), "bool"),
}


# --- listAttr ------------------------------------------------------------------------------------------------------

_TRANSFORM = (("visibility", "v"), ("translateX", "tx"), ("translateY", "ty"), ("translateZ", "tz"),
              ("rotateX", "rx"), ("rotateY", "ry"), ("rotateZ", "rz"), ("scaleX", "sx"), ("scaleY", "sy"),
              ("scaleZ", "sz"))
_ALL_TRANSFORM = ("visibility", "translate", "translateX", "translateY", "translateZ", "rotate", "rotateX", "rotateY",
                  "rotateZ", "scale", "scaleX", "scaleY", "scaleZ", "rotateOrder", "inheritsTransform")


def user_attrs(ob):
    """User-defined attribute names in the order they were added (a compound before its children)."""
    data = meta(ob)
    out = []
    for k in ob.keys():
        if k.startswith("_") or k.startswith("allset_") or k in out:
            continue
        note = data.get(k)
        par = note.get("parent") if note else None
        if par and par not in out:
            out.append(par)
            out += [c for c in data[par].get("children", ()) if c not in out]
        if k not in out:
            out.append(k)
    out += [k for k, v in data.items() if k not in out and "children" in v]
    return out


def listAttr(*args, **kwargs):
    """Maya ``listAttr``: the transform channels and user-defined attributes of an object, filtered by ``-k`` /
    ``-cb`` / ``-ud`` / ``-l`` / ``-u`` / ``-s`` / ``-v`` / ``-st`` (wildcards); None when nothing matches."""
    import fnmatch
    f = _Flags("listAttr", kwargs)
    keyable = f.get("keyable", "k", False)
    cb_only = f.get("channelBox", "cb", False)
    user = f.get("userDefined", "ud", False)
    locked = f.get("locked", "l", False)
    unlocked = f.get("unlocked", "u", False)
    f.get("settable", "se", False)
    f.get("visible", "v", False)
    f.get("scalar", "s", False)
    f.get("read", "r", False)
    f.get("write", "w", False)
    f.get("connectable", "c", False)
    f.get("hasData", "hd", False)
    f.get("multi", "m", False)
    f.get("shortNames", "sn", False)
    pattern = f.get("string", "st")
    f.done()
    names = list(_flatten(args))
    obs = _shim._objects(names)
    cb = _shim._cb()
    out = []
    for ob in obs:
        rows = []          # (name, key or None)
        if not user:
            if keyable or cb_only or locked or unlocked:
                rows += list(_TRANSFORM)
            else:
                rows += [(n, _shim._SCALAR.get(n)) for n in _ALL_TRANSFORM]
        data = meta(ob)
        for n in user_attrs(ob):
            rows.append((n, cb.CUSTOM_PREFIX + n if n in ob.keys() and not isinstance(ob[n], str)
                         and data.get(n, {}).get("type") != "typed" else None))
        for n, key in rows:
            if keyable and not (key and _shim._keyable(ob, key)):
                continue
            if cb_only and not (key and not cb.is_keyable(ob, key) and not cb.is_hidden(ob, key)):
                continue
            if locked and not (key and cb.is_locked(ob, key)):
                continue
            if unlocked and key and cb.is_locked(ob, key):
                continue
            if pattern is not None and not any(fnmatch.fnmatchcase(n, p) for p in
                                               (pattern if isinstance(pattern, (list, tuple)) else [pattern])):
                continue
            out.append(n)
    return out or None


# --- registration ---------------------------------------------------------------------------------------------------

_ORIG = {}


def _extend_shim():
    for fn in (addAttr, getAttr, setAttr, objExists):
        old = getattr(_shim, fn.__name__)
        _ORIG[fn.__name__] = old
        fn.__wrapped__ = old
        setattr(_shim, fn.__name__, fn)


_extend_shim()

__all__ = ["listAttr"]
