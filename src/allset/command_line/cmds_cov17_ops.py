# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 17 (parity scenarios 2800-2855; values from Maya 2027.3):

- nCloth texture / per-vertex maps: an nCloth's ``<attr>Map`` (a texture plug connected with ``connectAttr``),
  ``<attr>MapType`` (0 None, 1 Per-vertex, 2 Texture; Maya's default 2) and ``<attr>PerVertex`` (doubleArray) for
  the 21 maps of the nCloth > Convert menus (bend, bounce, mass ...).
- nComponent nodes: each nConstraint's member mesh has an ``nComponentN`` (``ls -type nComponent``, ``nodeType``)
  with strength / glueStrength / weight, their maps, map types and per-vertex values.
- nCloth / nConstraint > Convert Texture to Vertex Map (``nClothTextureMapToVtxMap <attr>Map ""``,
  ``nComponentTextureMapToVtxMap <attr>Map``): the texture on the map sampled at each vertex's UV (ramp: U / V ramp
  with its entries and interpolation; checker; outAlpha is the luminance like ``colorAtPoint``) into
  ``<attr>PerVertex``; the selection must be nCloth meshes ("Must select nCloth objects").
- nCloth / nConstraint > Convert Vertex to Texture Map (``nClothVtxMapToTextureMap 1 { "bounceMap", "bounce", "1",
  "" }``): the per-vertex values painted over the UVs into a 256 x 256 image in the sourceImages rule (GUI Maya
  2027: ``<nClothShape>_vtx_<attr>Map<N>.iff``, also for an nComponent's map, each pixel the value interpolated at
  its centre, rounded down to 8 bits; the kit writes the same name as PNG, Blender writes no Maya IFF, and never
  overwrites an existing image: N counts up), a ``fileN`` reading it drives ``<attr>Map`` and the map type stays
  (GUI Maya keeps Per-vertex; headless mayapy stops in the 3D Paint tool).
- dynamicConstraint attributes glueStrength / strength / tangentStrength / componentRelation /
  connectWithinComponent (Tearable Surface: glue strength 0.1, component relation 1, connect within component).
- Texturing / Hypershade > Update PSD Networks (UpdatePSDTextureItem, HypershadeUpdatePSDNetworks: psdUpdateTextures
  re-reads the selected psdFileTex images), Hypershade > Edit > Convert PSD to File Texture
  (HypershadeConvertPSDToFileTexture: hypergraphConvertSelectedPsdNodesToFile writes the PSD's layer set into the
  images rule as ``<psd>_<layer set>`` (Blender writes no Maya IFF: PNG) and a ``fileN`` takes the psdFileTex's
  outgoing connections; the psdFileTex leaves ``ls -textures``; the file node is selected).
- Reference Editor > Proxy: Add Proxy (``proxyAdd <ref node> <file> <tag>``: an unloaded proxy reference
  ``<ns><tag>RN`` and the proxy manager ``<ns>PM``; the reference's ``proxyTag`` becomes "original"), Reload Proxy
  as (``proxySwitch <proxy ref node>``: the kit's reference loads the proxy's file and takes its node name, the
  other proxies are unloaded reference nodes), Remove Proxy (``proxyRemove <proxy ref node>`` of an inactive proxy).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import os
import re

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["getAttr", "setAttr", "connectAttr", "disconnectAttr", "listConnections", "ls", "nodeType", "objExists",
            "referenceQuery", "nConstraintTearableSurface"]
_RUNTIME = ["UpdatePSDTextureItem", "HypershadeUpdatePSDNetworks", "HypershadeConvertPSDToFileTexture"]
_PROCS = ["nClothTextureMapToVtxMap", "nComponentTextureMapToVtxMap", "nClothVtxMapToTextureMap", "psdUpdateTextures",
          "hypergraphConvertSelectedPsdNodesToFile", "proxyAdd", "proxySwitch", "proxyRemove"]
__all__ = _WRAPPED + _RUNTIME + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
MAPS = "allset_cov17_maps"              # nCloth object: {plug: value} of its map attributes ("<attr>Map": source plug)
NCOMP = "allset_cov17_ncomponents"      # scene: {nComponentN: {"constraint", "mesh", "attrs": {plug: value}}}
NCOMP_DONE = "allset_cov17_ncomp"       # dynamicConstraint object: its nComponent names
DC_ATTRS = "allset_cov17_dc"            # dynamicConstraint object: {attr: value} beside DC_DEFAULTS
PSD_GONE = "allset_cov17_psd_converted"  # scene: [psdFileTex names converted to file textures]
PROXIES = "allset_cov17_proxies"        # scene: {proxy manager: {"active": node, "proxies": {node: {path, tag}}}}

CLOTH_MAPS = ("bend", "bendAngleDropoff", "bounce", "collideStrength", "compression", "damp", "deform", "drag",
              "fieldMagnitude", "friction", "inputAttract", "lift", "mass", "restLengthScale", "restitutionAngle",
              "rigidity", "stickiness", "stretch", "tangentialDrag", "thickness", "wrinkle")
# Maya's default of each nCloth <attr>Map value (unconnected)
CLOTH_MAP_VALUE = {"thickness": 0.1, "mass": 1.0, "stretch": 1.0, "compression": 1.0, "restLengthScale": 1.0,
                   "lift": 1.0, "drag": 1.0, "tangentialDrag": 1.0}
COMP_MAPS = ("strength", "glueStrength", "weight")
DC_DEFAULTS = {"glueStrength": 1.0, "strength": 20.0, "tangentStrength": 10.0, "componentRelation": 0,
               "connectWithinComponent": False, "glueStrengthScale": 1.0, "bend": False, "bendStrength": 20.0,
               "restLengthMethod": 0, "restLength": 0.0, "restLengthScale": 1.0, "dropoff": 1.0, "force": 0.0,
               "excludeCollisions": False, "maxDistance": 0.1, "constraintRelation": 0, "friction": 0.0,
               "singleSided": True}
TEARABLE = {"glueStrength": 0.1, "componentRelation": 1, "connectWithinComponent": True}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _r14a():
    from . import cmds_r14a_ops
    return cmds_r14a_ops


def _split(text):
    text = str(text)
    if "." not in text:
        return None, None
    node, plug = text.split(".", 1)
    return node.rsplit("|", 1)[-1], plug


def _dict(value):
    if value is None:
        return {}
    return value.to_dict() if hasattr(value, "to_dict") else dict(value)


def _unquote(arg):
    return str(arg).strip().strip(";").strip().strip('"')


# --- nCloth maps ----------------------------------------------------------------------------------------------------

def _cloth_node(name):
    r = _r14a()
    ob = r._node(name)
    return ob if ob is not None and r._kind(ob) == "nCloth" else None


def _cloth_plug(plug):
    """(base, suffix) of an nCloth map plug (``bounceMapType`` -> ("bounce", "MapType")), else None."""
    for suffix in ("MapType", "PerVertex", "Map"):
        if plug.endswith(suffix) and plug[:-len(suffix)] in CLOTH_MAPS:
            return plug[:-len(suffix)], suffix
    return None


def _map_default(base, suffix, comp=False):
    if suffix == "MapType":
        return 2
    if suffix == "PerVertex":
        return None
    return 1.0 if comp else CLOTH_MAP_VALUE.get(base, 0.0)


def _store_get(store, base, suffix, comp=False):
    key = base + suffix
    if key in store:
        v = store[key]
        if suffix == "PerVertex":
            return [float(x) for x in v] if v is not None else None
        if suffix == "Map" and isinstance(v, str):
            return _sample_plug(v)
        return v
    return _map_default(base, suffix, comp)


def _sample_plug(src):
    """getAttr of a map driven by a texture: Maya evaluates it at the origin of UV space."""
    node, plug = _split(src)
    vals = _sample(node, plug, [(0.0, 0.0)])
    return vals[0] if vals else 0.0


# --- nComponent nodes ------------------------------------------------------------------------------------------------

def _num(name):
    m = re.search(r"(\d+)$", name)
    return int(m.group(1)) if m else 0


def _components():
    """{nComponentN: {"constraint", "mesh", "attrs"}} for the scene's dynamicConstraints (assigned on first use, in
    the constraints' creation order, one per member mesh like Maya's)."""
    r = _r14a()
    scene = bpy.context.scene
    store = _dict(scene.get(NCOMP))
    alive = {o.name for o in r._by_kind("dynamicConstraint")}
    changed = False
    for name in [n for n, d in store.items() if d.get("constraint") not in alive]:
        del store[name]
        changed = True
    used = {_num(n) for n in store}
    for con in sorted(r._by_kind("dynamicConstraint"), key=lambda o: _num(o.name)):
        if con.get(NCOMP_DONE) is not None:
            continue
        names = []
        for mesh in con.get(r.MEMBER_MESHES, ()):
            i = 1
            while i in used:
                i += 1
            used.add(i)
            names.append(f"nComponent{i}")
            store[names[-1]] = {"constraint": con.name, "mesh": str(mesh), "attrs": {}}
        con[NCOMP_DONE] = names
        changed = True
    if changed:
        scene[NCOMP] = store
    return store


def _comp_plug(plug):
    for suffix in ("MapType", "PerVertex", "Map"):
        if plug.endswith(suffix) and plug[:-len(suffix)] in COMP_MAPS:
            return plug[:-len(suffix)], suffix
    if plug in COMP_MAPS:
        return plug, ""
    return None


def _comp_set(name, key, value):
    scene = bpy.context.scene
    store = _dict(scene.get(NCOMP))
    attrs = dict(store[name].get("attrs") or {})
    attrs[key] = value
    store[name]["attrs"] = attrs
    scene[NCOMP] = store


def _cloth_set(ob, key, value):
    store = _dict(ob.get(MAPS))
    store[key] = value
    ob[MAPS] = store


# --- dynamicConstraint attributes -----------------------------------------------------------------------------------

def _constraint(name):
    r = _r14a()
    ob = r._node(name)
    return ob if ob is not None and r._kind(ob) == "dynamicConstraint" else None


def _dc_value(ob, plug):
    own = _dict(ob.get(DC_ATTRS))
    return own.get(plug, DC_DEFAULTS[plug])


def nConstraintTearableSurface(*args, **kwargs):
    """nConstraint > Tearable Surface: as before, then Maya's tearable values on the new constraint (glue strength
    0.1, component relation 1, connect within component)."""
    out = _BASE["nConstraintTearableSurface"](*args, **kwargs)
    for ob in _shim._selection():
        if _constraint(ob.name) is not None:
            ob[DC_ATTRS] = dict(TEARABLE)
    return out


# --- wrapped attribute commands -------------------------------------------------------------------------------------

def getAttr(*args, **kwargs):
    """``getAttr``; also the nCloth / nComponent map attributes, the dynamicConstraint attributes kept here and a
    proxy reference node's ``proxyTag``."""
    if len(args) == 1 and not set(kwargs) - {"time", "t"}:
        node, plug = _split(args[0])
        if node is not None and plug in ("proxyTag", "ptag") and not kwargs:
            tag = _proxy_tag(node)
            if tag is not None:
                return tag
        if node is not None:
            comps = _components() if node.startswith("nComponent") else {}
            if node in comps:
                hit = _comp_plug(plug)
                if hit is not None:
                    base, suffix = hit
                    attrs = _dict(comps[node].get("attrs"))
                    if not suffix:
                        return float(attrs.get(base, 1.0))
                    return _store_get(attrs, base, suffix, comp=True)
                if plug == "componentType":
                    return 2
            ob = _cloth_node(node)
            if ob is not None:
                hit = _cloth_plug(plug)
                if hit is not None:
                    return _store_get(_dict(ob.get(MAPS)), *hit)
            ob = _constraint(node)
            if ob is not None and plug in DC_DEFAULTS:
                return _dc_value(ob, plug)
    return _BASE["getAttr"](*args, **kwargs)


def _value(base, suffix, value, typ):
    if suffix == "MapType":
        v = int(value)
        if v not in (0, 1, 2):
            raise RuntimeError(f"setAttr: {base}MapType takes 0, 1 or 2")
        return v
    if suffix == "PerVertex":
        if typ not in ("doubleArray", None):
            raise RuntimeError(f"setAttr: {base}PerVertex is a doubleArray")
        return [float(x) for x in _flatten([value])]
    return float(value)


def setAttr(*args, **kwargs):
    """``setAttr``; also the nCloth / nComponent map attributes (``-type doubleArray`` for ``<attr>PerVertex``) and
    the dynamicConstraint attributes kept here."""
    if len(args) == 2 and not set(kwargs) - {"type", "typ"}:
        node, plug = _split(args[0])
        typ = kwargs.get("type", kwargs.get("typ"))
        if node is not None:
            comps = _components() if node.startswith("nComponent") else {}
            hit = _comp_plug(plug) if node in comps else None
            if hit is not None:
                base, suffix = hit
                _comp_set(node, base + suffix, _value(base, suffix, args[1], typ))
                return None
            ob = _cloth_node(node)
            hit = _cloth_plug(plug) if ob is not None else None
            if hit is not None:
                base, suffix = hit
                _cloth_set(ob, base + suffix, _value(base, suffix, args[1], typ))
                return None
            ob = _constraint(node)
            if ob is not None and plug in DC_DEFAULTS:
                old = DC_DEFAULTS[plug]
                v = args[1]
                own = _dict(ob.get(DC_ATTRS))
                own[plug] = bool(v) if isinstance(old, bool) else int(v) if isinstance(old, int) else float(v)
                ob[DC_ATTRS] = own
                return None
    return _BASE["setAttr"](*args, **kwargs)


def _map_target(dst):
    """(setter, store getter) of a destination map plug (``nClothShape1.bounceMap``, ``nComponent1.strengthMap``)."""
    node, plug = _split(dst)
    if node is None:
        return None
    if node.startswith("nComponent") and node in _components():
        hit = _comp_plug(plug)
        if hit is not None and hit[1] == "Map":
            return ("comp", node, plug)
    ob = _cloth_node(node)
    if ob is not None:
        hit = _cloth_plug(plug)
        if hit is not None and hit[1] == "Map":
            return ("cloth", ob, plug)
    return None


def _map_source(target):
    kind, owner, plug = target
    if kind == "comp":
        v = _dict(_components()[owner].get("attrs")).get(plug)
    else:
        v = _dict(owner.get(MAPS)).get(plug)
    return v if isinstance(v, str) else None


def _map_store(target, value):
    kind, owner, plug = target
    if kind == "comp":
        if value is None:
            scene = bpy.context.scene
            store = _dict(scene.get(NCOMP))
            attrs = dict(store[owner].get("attrs") or {})
            attrs.pop(plug, None)
            store[owner]["attrs"] = attrs
            scene[NCOMP] = store
        else:
            _comp_set(owner, plug, value)
    else:
        store = _dict(owner.get(MAPS))
        if value is None:
            store.pop(plug, None)
        else:
            store[plug] = value
        owner[MAPS] = store


def connectAttr(*args, **kwargs):
    """``connectAttr``; also a texture output to an nCloth / nComponent ``<attr>Map``."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 2 and not set(kwargs) - {"force", "f"}:
        target = _map_target(names[1])
        if target is not None:
            src_node, _plug = _split(names[0])
            if src_node is None or not _shim.objExists(src_node):
                raise RuntimeError(f"connectAttr: No object matches name: {names[0]}")
            if _map_source(target) and not (kwargs.get("force") or kwargs.get("f")):
                raise RuntimeError(f"connectAttr: {names[1]} already has an incoming connection")
            _map_store(target, names[0])
            return None
    return _BASE["connectAttr"](*args, **kwargs)


def disconnectAttr(*args, **kwargs):
    """``disconnectAttr``; also a texture from an nCloth / nComponent ``<attr>Map``."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 2 and not kwargs:
        target = _map_target(names[1])
        if target is not None:
            if _map_source(target) != names[0]:
                raise RuntimeError(f"disconnectAttr: {names[0]} is not connected to {names[1]}")
            _map_store(target, None)
            return None
    return _BASE["disconnectAttr"](*args, **kwargs)


def listConnections(*args, **kwargs):
    """``listConnections``; also an nCloth / nComponent ``<attr>Map``'s texture."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not set(kwargs) - {"source", "s", "destination", "d", "plugs", "p"}:
        target = _map_target(names[0])
        if target is not None:
            if not kwargs.get("source", kwargs.get("s", True)):
                return None
            src = _map_source(target)
            if src is None:
                return None
            return [src] if kwargs.get("plugs", kwargs.get("p")) else [src.split(".", 1)[0]]
    return _BASE["listConnections"](*args, **kwargs)


def ls(*args, **kwargs):
    """``ls``; also -type nComponent / proxyManager / reference (the proxies), and -textures without the converted
    psdFileTex nodes."""
    typ = kwargs.get("type", kwargs.get("typ"))
    plain = not list(_flatten(args))
    if plain and set(kwargs) <= {"type", "typ"} and typ in ("nComponent", "proxyManager"):
        if typ == "nComponent":
            return sorted(_components(), key=_num)
        return sorted(_proxies())
    result = _BASE["ls"](*args, **kwargs)
    if plain and set(kwargs) <= {"type", "typ"} and typ == "reference":
        extra = [n for pm in _proxies().values() for n in pm["proxies"] if n != pm["active"]]
        return list(result or []) + [n for n in extra if n not in (result or [])]
    if (kwargs.get("textures") or kwargs.get("tex")) and isinstance(result, list):
        gone = set(bpy.context.scene.get(PSD_GONE, ()))
        if gone:
            result = [n for n in result if str(n) not in gone]
    return result


def nodeType(*args, **kwargs):
    """``nodeType``; also nComponent / proxyManager nodes."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs:
        if names[0] in _components():
            return "nComponent"
        if names[0] in _proxies():
            return "proxyManager"
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also nComponent / proxyManager nodes and inactive proxy reference nodes."""
    node = str(name).split(".", 1)[0]
    if not kwargs and (node in _components() or node in _proxies() or _inactive_proxy(node)):
        return True
    return _BASE["objExists"](name, **kwargs)


# --- texture sampling -----------------------------------------------------------------------------------------------

def _get(node, plug, default=None):
    try:
        return _shim.getAttr(f"{node}.{plug}")
    except (RuntimeError, ValueError, TypeError, AttributeError, KeyError):
        return default


def _rgb(value, default=(0.0, 0.0, 0.0)):
    if value is None:
        return default
    vals = list(_flatten([value]))
    if len(vals) == 1 and isinstance(vals[0], (tuple, list)):
        vals = list(vals[0])
    if len(vals) < 3:
        return default
    return tuple(float(x) for x in vals[:3])


def _luminance(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def _ramp_entries(node):
    try:
        ids = _shim.getAttr(f"{node}.colorEntryList", multiIndices=True) or []
    except (RuntimeError, ValueError, TypeError, AttributeError, KeyError):
        ids = []
    out = []
    for i in ids:
        pos = _get(node, f"colorEntryList[{i}].position", 0.0)
        out.append((float(pos), _rgb(_get(node, f"colorEntryList[{i}].color"))))
    return sorted(out, key=lambda e: e[0])


def _ramp(node, u, v):
    entries = _ramp_entries(node)
    if not entries:
        return (1.0, 1.0, 1.0)
    t = u if int(_get(node, "type", 0) or 0) == 1 else v
    interp = int(_get(node, "interpolation", 1) or 0)
    if t <= entries[0][0]:
        return entries[0][1]
    if t >= entries[-1][0]:
        return entries[-1][1]
    for (p0, c0), (p1, c1) in zip(entries, entries[1:]):
        if p0 <= t <= p1:
            if interp == 0 or p1 <= p0:
                return c0
            f = (t - p0) / (p1 - p0)
            if interp == 4:                       # smooth
                f = f * f * (3.0 - 2.0 * f)
            return tuple(a + (b - a) * f for a, b in zip(c0, c1))
    return entries[-1][1]


def _checker(node, u, v):
    """Maya's checker: 2 x 2 checks per UV tile, colour1 where the checks' parities match; on a check border the
    two colours average (the texture's filter)."""
    c1 = _rgb(_get(node, "color1"), (1.0, 1.0, 1.0))
    c2 = _rgb(_get(node, "color2"), (0.0, 0.0, 0.0))
    su, sv = u * 2.0, v * 2.0
    eps = 1e-6
    if abs(su - round(su)) < eps or abs(sv - round(sv)) < eps:
        return tuple((a + b) * 0.5 for a, b in zip(c1, c2))
    return c1 if int(su // 1) % 2 == int(sv // 1) % 2 else c2


def _sample(node, plug, uvs):
    """The texture output ``node.plug`` at each (u, v), like ``colorAtPoint``; None for a texture the kit can't
    evaluate."""
    try:
        kind = _shim.nodeType(node)
    except (RuntimeError, ValueError):
        return None
    if kind == "ramp":
        fn = _ramp
    elif kind == "checker":
        fn = _checker
    else:
        return None
    out = []
    for u, v in uvs:
        c = fn(node, u, v)
        if plug in ("outColorR", "ocr"):
            out.append(c[0])
        elif plug in ("outColorG", "ocg"):
            out.append(c[1])
        elif plug in ("outColorB", "ocb"):
            out.append(c[2])
        elif kind == "ramp" and not _get(node, "alphaIsLuminance", False):
            out.append(1.0)
        else:
            out.append(_luminance(c))
    return out


def _vertex_uvs(mesh):
    """(u, v) of each vertex of a mesh object: the UV of its first face corner (0, 0 without UVs)."""
    me = mesh.data
    uvs = [(0.0, 0.0)] * len(me.vertices)
    layer = me.uv_layers.active
    if layer is None:
        return uvs
    seen = set()
    for loop in me.loops:
        if loop.vertex_index in seen:
            continue
        seen.add(loop.vertex_index)
        uv = layer.data[loop.index].uv
        uvs[loop.vertex_index] = (float(uv[0]), float(uv[1]))
    return uvs


def _selected_cloths(cmd):
    """(nCloth object, mesh) of the selected nCloth meshes."""
    r = _r14a()
    sel = {o.name for o in _shim._selection()}
    out = []
    for cloth in r._by_kind("nCloth"):
        mesh = r._cloth_mesh(cloth)
        if mesh is not None and mesh.name in sel:
            out.append((cloth, mesh))
    if not out:
        raise RuntimeError(f"{cmd}: Must select nCloth objects.")
    return out


def _bake(cmd, attr, targets):
    """Sample each (setter, source plug, mesh) target's texture at the mesh's vertex UVs into its PerVertex."""
    base = attr[:-3] if attr.endswith("Map") else attr
    for target, mesh in targets:
        src = _map_source(target)
        if src is None:
            continue
        node, plug = _split(src)
        vals = _sample(node, plug, _vertex_uvs(mesh))
        if vals is None:
            raise RuntimeError(f"{cmd}: the kit can't sample a {_shim.nodeType(node)} texture (ramp, checker)")
        kind, owner, _p = target
        if kind == "comp":
            _comp_set(owner, base + "PerVertex", [float(x) for x in vals])
        else:
            _cloth_set(owner, base + "PerVertex", [float(x) for x in vals])


def nClothTextureMapToVtxMap(attr, *args, **kwargs):
    """nCloth > Convert Texture to Vertex Map > <attribute> (``nClothTextureMapToVtxMap bounceMap ""``): the texture
    connected to each selected nCloth's ``<attr>Map`` sampled at the vertex UVs into ``<attr>PerVertex`` (the map
    type stays)."""
    _Flags("nClothTextureMapToVtxMap", kwargs).done()
    attr = _unquote(attr)
    if attr[:-3] not in CLOTH_MAPS or not attr.endswith("Map"):
        raise RuntimeError(f"nClothTextureMapToVtxMap: {attr} is not an nCloth map")
    cloths = _selected_cloths("nClothTextureMapToVtxMap")
    _bake("nClothTextureMapToVtxMap", attr, [(("cloth", c, attr), m) for c, m in cloths])
    return None


def nComponentTextureMapToVtxMap(attr, *args, **kwargs):
    """nConstraint > Convert Texture to Vertex Map > <attribute> (``nComponentTextureMapToVtxMap strengthMap``): the
    texture on ``<attr>Map`` of each nComponent of the selected nCloth meshes sampled at the vertex UVs into
    ``<attr>PerVertex``."""
    _Flags("nComponentTextureMapToVtxMap", kwargs).done()
    attr = _unquote(attr)
    if attr[:-3] not in COMP_MAPS or not attr.endswith("Map"):
        raise RuntimeError(f"nComponentTextureMapToVtxMap: {attr} is not an nComponent map")
    meshes = {m.name: m for _c, m in _selected_cloths("nComponentTextureMapToVtxMap")}
    comps = sorted(_components().items(), key=lambda i: _num(i[0]))
    targets = [(("comp", name, attr), meshes[d["mesh"]]) for name, d in comps
               if d.get("mesh") in meshes]
    _bake("nComponentTextureMapToVtxMap", attr, targets)
    return None


def _paint_uvs(mesh, values, size=256):
    """[r, g, b, a] floats of a ``size`` x ``size`` image: ``values`` (one per vertex) interpolated over the mesh's
    UV triangles (black where no face covers)."""
    import numpy as np
    me = mesh.data
    img = np.zeros((size, size), dtype=np.float32)
    layer = me.uv_layers.active
    if layer is not None:
        me.calc_loop_triangles()
        ys, xs = np.mgrid[0:size, 0:size]
        px = (xs + 0.5) / size
        py = (ys + 0.5) / size
        for tri in me.loop_triangles:
            uv = [layer.data[li].uv for li in tri.loops]
            val = [values[vi] if vi < len(values) else 0.0 for vi in tri.vertices]
            (x0, y0), (x1, y1), (x2, y2) = [(float(u[0]), float(u[1])) for u in uv]
            den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if abs(den) < 1e-12:
                continue
            a = ((y1 - y2) * (px - x2) + (x2 - x1) * (py - y2)) / den
            b = ((y2 - y0) * (px - x2) + (x0 - x2) * (py - y2)) / den
            c = 1.0 - a - b
            inside = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6)
            img[inside] = (a * val[0] + b * val[1] + c * val[2])[inside]
    img = np.floor(np.clip(img, 0.0, 1.0) * 255.0 + 1e-4) / 255.0     # Maya's 8-bit file rounds down
    rgba = np.repeat(img.reshape(-1, 1), 4, axis=1)
    rgba[:, 3] = 1.0
    return rgba.ravel().tolist()


def _source_images():
    try:
        root = _shim.workspace(query=True, rootDirectory=True) or ""
        rule = _shim.workspace(fileRuleEntry="sourceImages") or "sourceimages"
    except (RuntimeError, TypeError, AttributeError):
        root, rule = "", "sourceimages"
    rule = str(rule)
    return rule if os.path.isabs(rule) else os.path.join(str(root), rule)


def _free_image(folder, stem):
    """``<folder>/<stem><N>.png`` with the first N from 1 that names no existing file."""
    n = 1
    while os.path.exists(os.path.join(folder, f"{stem}{n}.png")):
        n += 1
    return os.path.join(folder, f"{stem}{n}.png")


def nClothVtxMapToTextureMap(*tokens, **kwargs):
    """nCloth / nConstraint > Convert Vertex to Texture Map > <attribute> (``nClothVtxMapToTextureMap 1 { "bounceMap",
    "bounce", "1", "" }``): each selected nCloth's (or its nComponents') ``<attr>PerVertex`` painted over the UVs
    into a file texture (``<nClothShape>_vtx_<attr>Map<N>.png``) that then drives ``<attr>Map``; the map type
    stays (GUI Maya 2027)."""
    _Flags("nClothVtxMapToTextureMap", kwargs).done()
    quoted = re.findall(r'"([^"]*)"', " ".join(str(t) for t in tokens))
    if not quoted:
        raise RuntimeError('nClothVtxMapToTextureMap: give { "<attr>Map", "<attr>", ... }')
    attr = quoted[0]
    base = attr[:-3] if attr.endswith("Map") else ""
    cloths = _selected_cloths("nClothVtxMapToTextureMap")
    if base in CLOTH_MAPS:
        targets = [(("cloth", c, attr), m, _shim.shape_of(c) or c.name) for c, m in cloths]
    elif base in COMP_MAPS:
        # the image is named after the nCloth shape of the component's mesh, like an nCloth map
        meshes = {m.name: (m, _shim.shape_of(c) or c.name) for c, m in cloths}
        targets = [(("comp", n, attr), meshes[d["mesh"]][0], meshes[d["mesh"]][1])
                   for n, d in sorted(_components().items(), key=lambda i: _num(i[0])) if d.get("mesh") in meshes]
    else:
        raise RuntimeError(f"nClothVtxMapToTextureMap: {attr} is not an nCloth / nComponent map")
    folder = _source_images()
    os.makedirs(folder, exist_ok=True)
    for target, mesh, owner in targets:
        kind, node, _p = target
        if kind == "comp":
            values = _store_get(_dict(_components()[node].get("attrs")), base, "PerVertex", comp=True)
        else:
            values = _store_get(_dict(node.get(MAPS)), base, "PerVertex")
        if not values:
            raise RuntimeError(f"nClothVtxMapToTextureMap: {node if kind == 'comp' else owner} has no per-vertex "
                               f"{base} values")
        dest = _free_image(folder, f"{owner}_vtx_{attr}")
        _save_png(dest, 256, 256, _paint_uvs(mesh, values))
        fnode = _shim.shadingNode("file", asTexture=True)
        _shim.setAttr(f"{fnode}.fileTextureName", dest, type="string")
        _map_store(target, f"{fnode}.outAlpha")
    _shim.select([m.name for _c, m in cloths])
    return None


# --- PSD networks ---------------------------------------------------------------------------------------------------

def _selected_psd(cmd):
    out = []
    for n in _shim.ls(selection=True) or ():
        try:
            if _shim.nodeType(str(n)) == "psdFileTex":
                out.append(str(n))
        except (RuntimeError, ValueError):
            continue
    return out


def psdUpdateTextures(*args, **kwargs):
    """Update PSD Networks (``psdUpdateTextures``): the selected psdFileTex images are read again from disk."""
    _Flags("psdUpdateTextures", kwargs).done()
    for node in _selected_psd("psdUpdateTextures"):
        path = _get(node, "fileTextureName", "")
        for img in bpy.data.images:
            if path and img.filepath and \
                    os.path.normcase(bpy.path.abspath(img.filepath)) == os.path.normcase(str(path)):
                img.reload()
    return None


def UpdatePSDTextureItem(*args, **kwargs):
    """Texturing > Update PSD Networks."""
    _runtime("UpdatePSDTextureItem", args, kwargs)
    return psdUpdateTextures()


def HypershadeUpdatePSDNetworks(*args, **kwargs):
    """Hypershade > Edit > Update PSD Networks."""
    _runtime("HypershadeUpdatePSDNetworks", args, kwargs)
    return psdUpdateTextures()


def _images_dir():
    try:
        root = _shim.workspace(query=True, rootDirectory=True) or ""
        rule = _shim.workspace(fileRuleEntry="images") or "images"
    except (RuntimeError, TypeError, AttributeError):
        root, rule = "", "images"
    rule = str(rule)
    return rule if os.path.isabs(rule) else os.path.join(str(root), rule)


def _outgoing(node):
    try:
        pairs = _shim.listConnections(node, source=False, destination=True, plugs=True, connections=True) or []
    except (RuntimeError, ValueError, TypeError):
        return []
    return list(zip(pairs[0::2], pairs[1::2]))


def _psd_composite(path):
    """(width, height, [r, g, b, a floats per pixel, bottom row first]) of a Photoshop file's merged image (8-bit
    RGB / RGBA, raw or RLE channels)."""
    import struct
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] != b"8BPS":
        raise RuntimeError(f"{path}: not a Photoshop file")
    version, channels, h, w, depth, mode = struct.unpack(">H6xHIIHH", data[4:26])
    if version != 1 or depth != 8 or mode != 3:
        raise RuntimeError(f"{path}: the kit reads 8-bit RGB Photoshop files only")
    pos = 26
    for _section in range(3):                       # colour mode data, image resources, layer and mask info
        pos += 4 + struct.unpack(">I", data[pos:pos + 4])[0]
    comp = struct.unpack(">H", data[pos:pos + 2])[0]
    pos += 2
    planes = []
    if comp == 0:
        for c in range(channels):
            planes.append(data[pos + c * w * h:pos + (c + 1) * w * h])
    elif comp == 1:
        counts = struct.unpack(">%dH" % (channels * h), data[pos:pos + 2 * channels * h])
        pos += 2 * channels * h
        for c in range(channels):
            plane = bytearray()
            for row in range(h):
                end = pos + counts[c * h + row]
                while pos < end:
                    n = data[pos] - 256 if data[pos] > 127 else data[pos]
                    pos += 1
                    if n >= 0:
                        plane += data[pos:pos + n + 1]
                        pos += n + 1
                    elif n != -128:
                        plane += bytes([data[pos]]) * (1 - n)
                        pos += 1
            planes.append(bytes(plane))
    else:
        raise RuntimeError(f"{path}: compressed Photoshop image data ({comp}) isn't supported")
    alpha = planes[3] if channels > 3 else None
    pixels = []
    for row in range(h - 1, -1, -1):              # Blender images start at the bottom row
        for x in range(w):
            i = row * w + x
            pixels += [planes[0][i] / 255.0, planes[1][i] / 255.0, planes[2][i] / 255.0,
                       alpha[i] / 255.0 if alpha is not None else 1.0]
    return w, h, pixels


def _save_png(dest, w, h, pixels):
    img = bpy.data.images.new(os.path.basename(dest), w, h, alpha=True)
    try:
        img.pixels.foreach_set(pixels)
        img.filepath_raw = dest
        img.file_format = 'PNG'
        img.save()
    finally:
        bpy.data.images.remove(img)


def hypergraphConvertSelectedPsdNodesToFile(*args, **kwargs):
    """Hypershade > Edit > Convert PSD to File Texture: each selected psdFileTex's layer set written into the images
    rule as ``<psd name>_<layer set>`` (PNG: Blender writes no Maya IFF) and a new ``fileN`` reading it takes the
    psdFileTex's outgoing connections; the file nodes are selected."""
    _Flags("hypergraphConvertSelectedPsdNodesToFile", kwargs).done()
    nodes = _selected_psd("hypergraphConvertSelectedPsdNodesToFile")
    if not nodes:
        raise RuntimeError("Convert PSD to File Texture: select a psdFileTex node")
    out = []
    scene = bpy.context.scene
    for node in nodes:
        path = str(_get(node, "fileTextureName", "") or "")
        if not os.path.isfile(path):
            raise RuntimeError(f"Convert PSD to File Texture: {path or node}: no such file")
        layer_set = str(_get(node, "layerSetName", "Composite") or "Composite")
        folder = _images_dir()
        os.makedirs(folder, exist_ok=True)
        dest = os.path.join(folder, "%s_%s.png" % (os.path.splitext(os.path.basename(path))[0], layer_set))
        if layer_set != "Composite":
            raise RuntimeError(f"Convert PSD to File Texture: the kit reads only the Composite layer set ({node})")
        _save_png(dest, *_psd_composite(path))
        fnode = _shim.shadingNode("file", asTexture=True)
        _shim.setAttr(f"{fnode}.fileTextureName", dest, type="string")
        for src, dst in _outgoing(node):
            if src.split(".", 1)[1] in ("message", "msg"):      # the texture list: the new node has its own
                continue
            _shim.disconnectAttr(src, dst)
            _shim.connectAttr(f"{fnode}.{src.split('.', 1)[1]}", dst, force=True)
        gone = list(scene.get(PSD_GONE, ()))
        if node not in gone:
            scene[PSD_GONE] = gone + [node]
        out.append(fnode)
    _shim.select(out)
    return None


def HypershadeConvertPSDToFileTexture(*args, **kwargs):
    """Hypershade > Edit > Convert PSD to File Texture."""
    _runtime("HypershadeConvertPSDToFileTexture", args, kwargs)
    return hypergraphConvertSelectedPsdNodesToFile()


# --- reference proxies ----------------------------------------------------------------------------------------------

def _refs():
    from ..operators import references
    return references


def _proxies():
    return {k: _dict(v) for k, v in _dict(bpy.context.scene.get(PROXIES)).items()}


def _save_proxies(store):
    bpy.context.scene[PROXIES] = store


def _manager_of(node):
    return next((pm for pm, d in _proxies().items() if node in d["proxies"]), None)


def _inactive_proxy(node):
    pm = _manager_of(node)
    return pm is not None and _proxies()[pm]["active"] != node


def _kit_ref(node):
    return _refs().find(str(node))


def proxyAdd(ref_node, path, tag, *args, **kwargs):
    """Reference Editor > Proxy > Add Proxy (``proxyAdd <ref node> <file> <tag>``): an unloaded proxy reference node
    ``<namespace><tag>RN`` of ``file``, both in the proxy manager ``<namespace>PM`` (the reference's tag:
    "original"); the proxy manager is selected."""
    _Flags("proxyAdd", kwargs).done()
    ref_node, path, tag = _unquote(ref_node), _unquote(path), _unquote(tag)
    if not tag:
        raise RuntimeError("proxyAdd: give a proxy tag")
    store = _proxies()
    pm = _manager_of(ref_node)
    ref = _kit_ref(ref_node) if pm is None else None
    if pm is None:
        if ref is None:
            raise RuntimeError(f"proxyAdd: Reference node '{ref_node}' not found")
        pm = f"{ref.name}PM"
        store[pm] = {"active": ref_node, "namespace": ref.name,
                     "proxies": {ref_node: {"path": _refs().path_of(ref).replace("\\", "/"), "tag": "original"}}}
    entry = store[pm]
    proxies = _dict(entry["proxies"])
    if any(_dict(p).get("tag") == tag for p in proxies.values()):
        raise RuntimeError(f"proxyAdd: the proxy tag '{tag}' is already used")
    node = f"{entry['namespace']}{tag}RN"
    proxies[node] = {"path": str(path).replace("\\", "/"), "tag": tag}
    entry["proxies"] = proxies
    store[pm] = entry
    _save_proxies(store)
    from . import cmds_nodes
    cmds_nodes.select_nodes([pm])                # Maya selects the proxy manager
    return node


def proxySwitch(node, *args, **kwargs):
    """Reference Editor > Proxy > Reload Proxy as > <tag> (``proxySwitch <proxy ref node>``): the reference loads
    that proxy's file; the proxy node becomes the loaded one, the others are unloaded."""
    _Flags("proxySwitch", kwargs).done()
    node = _unquote(node)
    pm = _manager_of(node)
    if pm is None:
        raise RuntimeError(f"proxySwitch: '{node}' is not a proxy reference node")
    store = _proxies()
    entry = store[pm]
    if entry["active"] == node:
        return None
    ref = _kit_ref(entry["active"])
    if ref is None:
        raise RuntimeError(f"proxySwitch: Reference node '{entry['active']}' not found")
    from . import cmds_cov14_ops
    refs = _refs()
    path = _dict(entry["proxies"])[node]["path"]
    ns = ref.name
    if not refs.is_loaded(ref):
        refs.set_loaded(ref, True)
    ref = refs.replace(ref, cmds_cov14_ops._file_blend(path), bpy.context)[0]
    cmds_cov14_ops._namespace_shapes(ref.all_objects, ns)
    ref[refs.NODE] = node
    entry["active"] = node
    store[pm] = entry
    _save_proxies(store)
    _shim.select(clear=True)
    _shim._view_layer()
    return None


def proxyRemove(node, *args, **kwargs):
    """Reference Editor > Proxy > Remove Proxy (``proxyRemove <proxy ref node>``): an inactive proxy leaves the
    proxy manager (the active one can't be removed, like Maya)."""
    _Flags("proxyRemove", kwargs).done()
    node = _unquote(node)
    pm = _manager_of(node)
    if pm is None:
        raise RuntimeError(f"proxyRemove: '{node}' is not a proxy reference node")
    store = _proxies()
    entry = store[pm]
    if entry["active"] == node:
        raise RuntimeError(f"Node {node} is the active proxy and cannot be removed")
    proxies = _dict(entry["proxies"])
    proxies.pop(node, None)
    entry["proxies"] = proxies
    store[pm] = entry
    _save_proxies(store)
    return None


def referenceQuery(*args, **kwargs):
    """``referenceQuery``; also an inactive proxy reference node (-isLoaded: False, -filename, -referenceNode,
    -namespace)."""
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and _inactive_proxy(names[0]):
        f = _Flags("referenceQuery", dict(kwargs))
        loaded = f.get("isLoaded", "il", False)
        fname = f.get("filename", "f", False)
        rfn = f.get("referenceNode", "rfn", False)
        ns = f.get("namespace", "ns", False)
        f.get("withoutCopyNumber", "wcn", False)
        f.get("shortName", "shn", False)
        f.done()
        entry = _proxies()[_manager_of(names[0])]
        if loaded:
            return False
        if fname:
            return _dict(entry["proxies"])[names[0]]["path"]
        if rfn:
            return names[0]
        if ns:
            return ":" + entry["namespace"]
        raise RuntimeError("referenceQuery: give a query flag")
    return _BASE["referenceQuery"](*args, **kwargs)


def _proxy_tag(node):
    pm = _manager_of(node)
    if pm is None:
        return None
    return _dict(_proxies()[pm]["proxies"])[node]["tag"]

