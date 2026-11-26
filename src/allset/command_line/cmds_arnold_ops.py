# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Arnold for Maya (MtoA 5.6.4, tag arnold; parity scenarios 3800-3899, values from Maya 2027.3
with the bundle's MtoA):

- every MtoA node type (``arnold_data``: listAttr order, keyable list, getAttr types and new-node values, ranges,
  enums, short names, classification): ``createNode`` / ``shadingNode`` make it named like Maya (``aiStandardSurface1``;
  a DAG type: ``transform1`` with the shape ``aiAreaLight1``), selected, joined to Maya's default lists
  (``defaultShaderList1.shaders[6+]`` / ``defaultTextureList1.textures[i]`` / ``defaultRenderUtilityList1.utilities[i]``,
  a light's ``lightData -> lightList1.lights[i]``, aiImage's colour-management plugs from defaultColorMgtGlobals);
  ``getAttr`` (values, -type, -multiIndices, Maya's errors), ``setAttr`` (hard ranges, enums, strings, compounds,
  multi elements), ``listAttr`` (-k, -st, -ud), ``attributeQuery``, ``nodeType`` (-inherited), ``getClassification``,
  ``objExists``, ``ls`` (-type, -textures; Arnold lights are locators, not ``-lights``), ``delete``, ``rename``,
  ``removeMultiInstance``.
- where a node lives: a shader (aiStandardSurface, aiMixShader, ... any surface / volume shader) is a Blender material
  (shading groups, ``sets -forceElement`` and the Hypershade work as for Maya's materials); an Arnold light / portal /
  blocker / standin is an object (aiAreaLight / aiLightPortal: an area light, aiPhotometricLight: a point light, the
  others an Empty); any other node is a data node (cmds_r11b_ops' scene store). Set values are kept on the material /
  object / data node (``VALUES``, unset = MtoA's default); ``operators/arnold_build.py`` turns them into Blender
  shader nodes, light settings, World and Cycles render settings.
- connections with an Arnold node (or an ai* attribute of a Maya node) on either side are kept in one scene table
  (``CONNS``, newest serial last); ``listConnections`` lists a node's plugs in the order they were first connected and
  a plug's destinations newest first, like Maya. A shader's ``outColor -> <SG>.surfaceShader`` goes through the kit's
  shading groups (cmds_uv_ops / cmds_material_ops).
- the ai* attributes MtoA adds to Maya's node types (mesh, curves, lights, camera, shaders, shading groups) exist once
  ``loadPlugin mtoa`` ran (or an Arnold node exists): listed after the node's own attributes, values kept on the
  object / material / scene.
- ``loadPlugin mtoa`` / ``pluginInfo``, ``listSets -object``, ``sets -q defaultLightSet`` with Arnold lights,
  ``arnoldFlushCache`` (no scene change in the kit: Blender keeps no Arnold texture cache).
- the ``mtoa`` Python package scripts import (``mtoa.core.createOptions``, ``mtoa.utils.createLocator`` /
  ``createMeshLight``, ``mtoa.aovs.AOVInterface``) is ``command_line/mtoa_api.py``.

Loaded by cmds_shim.py after the other modules (it wraps their commands)."""

import fnmatch

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from . import arnold_data as ad

_WRAPPED = ["createNode", "shadingNode", "getAttr", "setAttr", "listAttr", "attributeQuery", "nodeType",
            "objExists", "ls", "delete", "rename", "connectAttr", "disconnectAttr", "isConnected", "listConnections",
            "listHistory", "sets", "loadPlugin", "select", "duplicate"]
_NEW = ["getClassification", "pluginInfo", "listSets", "removeMultiInstance", "arnoldFlushCache"]
__all__ = list(_NEW)
MEL_PROCS = ()
_BASE = {}

VALUES = "allset_ai"              # material / object / data node: {plug key: value} set (unset = MtoA's default)
TYPE = "allset_ai_type"           # material / object: its MtoA type
ORDER = "allset_ai_order"         # creation serial (ls order)
LIST_SERIAL = "allset_ai_lser"   # the default-list connection's serial (listConnections order)
LIST = "allset_ai_list"           # material / object / data node: its default-list plug ("defaultShaderList1.shaders[6]")
EXT = "allset_ai_ext"             # object / material / scene ({node: {...}}): ai* attributes of Maya nodes
CONNS = "allset_ai_conns"         # scene: {destination plug: "<serial>|<source plug>"}
SERIAL = "allset_ai_serial"       # scene: last serial given (connections, creation order)
KEPT = "allset_ai_kept"           # Arnold node: multi elements that stay after their connection went ("aovList[1]")
LOADED = {"mtoa": False}          # loadPlugin mtoa ran this session (Maya keeps a plug-in loaded across file -new)
PLUGIN = "mtoa"
_LISTS = {"shader": ("defaultShaderList1", "shaders", 6), "texture": ("defaultTextureList1", "textures", 0),
          "utility": ("defaultRenderUtilityList1", "utilities", 0), "light": ("lightList1", "lights", 0)}
_CM_LINKS = (("colorManagementEnabled", "defaultColorMgtGlobals.cmEnabled"),
             ("colorManagementConfigFileEnabled", "defaultColorMgtGlobals.configFileEnabled"),
             ("colorManagementConfigFilePath", "defaultColorMgtGlobals.configFilePath"),
             ("workingSpace", "defaultColorMgtGlobals.workingSpaceName"))


def _extend_shim():
    for name in _WRAPPED:
        old = getattr(_shim, name, None)
        _BASE[name] = old
        fn = globals()["_" + name]
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, getattr(old, "__doc__", None), old
        setattr(_shim, name, fn)


def _build():
    from ..operators import arnold_build
    return arnold_build


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


def _material_mod():
    from ..operators import material
    return material


def _scene():
    return bpy.context.scene


def _plain(v):
    """An ID property value as plain Python (lists for arrays, dicts for groups)."""
    if hasattr(v, "to_dict"):
        return v.to_dict()
    if hasattr(v, "to_list"):
        return v.to_list()
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    try:
        return [_plain(x) for x in v]
    except TypeError:
        return v


def _next_serial():
    scene = _scene()
    n = int(scene.get(SERIAL, 0)) + 1
    scene[SERIAL] = n
    return n


def loaded():
    """MtoA counts as loaded: ``loadPlugin mtoa`` ran, or the scene holds an Arnold node."""
    if LOADED["mtoa"]:
        return True
    try:
        return bool(all_nodes())
    except (AttributeError, RuntimeError):
        return False


def set_loaded(on=True):
    LOADED["mtoa"] = bool(on)


# --- nodes -----------------------------------------------------------------------------------------------------------

class Node:
    """An Arnold node of the scene: ``kind`` 'data' (a data node), 'mat' (a material), 'shape' (an object's shape)."""

    def __init__(self, kind, name, typ, owner):
        self.kind, self.name, self.type, self.owner = kind, name, typ, owner

    def store(self, create=False):
        if self.kind == 'data':
            d = _r11b()._nodes(create=create).get(self.name)
            if d is None:
                return {}
            if VALUES not in d:
                if not create:
                    return {}
                d[VALUES] = {}
            return d[VALUES]
        if VALUES not in self.owner:
            if not create:
                return {}
            self.owner[VALUES] = {}
        return self.owner[VALUES]

    def meta(self, key, default=None):
        if self.kind == 'data':
            d = _r11b()._nodes().get(self.name)
            v = d.get(key, default) if d is not None else default
        else:
            v = self.owner.get(key, default)
        return _plain(v)

    def set_meta(self, key, value):
        if self.kind == 'data':
            _r11b()._nodes(create=True)[self.name][key] = value
        else:
            self.owner[key] = value

    def __repr__(self):
        return f"Node({self.kind}, {self.name}, {self.type})"


def _data_nodes():
    return {n: d for n, d in _r11b()._nodes().items() if ad.is_type(d.get("type"))}


def all_nodes():
    """Every Arnold node of the scene."""
    out = []
    for n, d in _data_nodes().items():
        out.append(Node('data', n, d.get("type"), None))
    for m in bpy.data.materials:
        t = m.get(TYPE)
        if isinstance(t, str) and ad.is_type(t):
            out.append(Node('mat', m.name, t, m))
    for ob in bpy.data.objects:
        t = ob.get(TYPE)
        if isinstance(t, str) and ad.is_type(t):
            out.append(Node('shape', _shim.shape_of(ob), t, ob))
    return out


def find(name):
    """The Arnold node named ``name`` (a DAG path's last part), or None."""
    name = str(name).rsplit("|", 1)[-1]
    if not name:
        return None
    d = _r11b()._nodes().get(name)
    if d is not None and ad.is_type(d.get("type")):
        return Node('data', name, d.get("type"), None)
    m = bpy.data.materials.get(name)
    if m is not None and isinstance(m.get(TYPE), str) and ad.is_type(m.get(TYPE)):
        return Node('mat', name, m[TYPE], m)
    for ob in bpy.data.objects:
        t = ob.get(TYPE)
        if isinstance(t, str) and ad.is_type(t) and _shim.shape_of(ob) == name:
            return Node('shape', name, t, ob)
    return None


def _split(text):
    from .cmds_nodes import split_plug
    return split_plug(str(text))


def _maya_type(name):
    try:
        return _BASE["nodeType"](name)
    except (RuntimeError, ValueError, TypeError, KeyError):
        pass
    if _is_sg(name):                 # a script's empty shading group (sets -renderable -empty)
        return "shadingEngine"
    return None


class ExtNode:
    """A Maya node with MtoA's ai* attributes (mesh, lights, camera, shaders, shading groups, ...)."""

    def __init__(self, name, maya_type, owner):
        self.name, self.type, self.owner = name, maya_type, owner
        self.key = "ext:" + maya_type

    def store(self, create=False):
        if self.owner is not None:
            if EXT not in self.owner:
                if not create:
                    return {}
                self.owner[EXT] = {}
            return self.owner[EXT]
        scene = _scene()
        if EXT not in scene:
            if not create:
                return {}
            scene[EXT] = {}
        if self.name not in scene[EXT]:
            if not create:
                return {}
            scene[EXT][self.name] = {}
        return scene[EXT][self.name]


def find_ext(name):
    """The Maya node ``name`` when MtoA extends its type (and MtoA is loaded), else None."""
    if not loaded():
        return None
    name = str(name).rsplit("|", 1)[-1]
    t = _maya_type(name)
    if t is None or ad.ext(t) is None:
        return None
    owner = None
    from .cmds_nodes import _dag
    dag = _dag(name)
    if dag is not None:
        owner = dag[1]
    else:
        m = bpy.data.materials.get(name)
        if m is not None:
            owner = m
    return ExtNode(name, t, owner)


# --- creation ----------------------------------------------------------------------------------------------------------

def _taken():
    return _r11b()._taken()


def _unique(name):
    return _r11b()._unique(str(name))


def _next_name(base, taken=None):
    return _r11b()._next(base, taken)


def _list_plug(kind):
    """The next free element of default list ``kind`` (Arnold nodes and the kit's shading nodes counted)."""
    lst, field, base = _LISTS[kind]
    used = set()
    for n in all_nodes():
        p = n.meta(LIST)
        if isinstance(p, str) and p.startswith(f"{lst}.{field}["):
            used.add(int(p[len(lst) + len(field) + 2:-1]))
    if kind in ("shader", "texture", "utility"):
        from . import cmds_shading_nodes as sn
        for g in sn.all_nodes():
            e = sn.list_entry(g)
            if e is not None and e[0] == kind:
                used.add(int(e[1]) + sn.LIST_BASE.get(kind, 0))
    if kind == "light":
        used |= set(range(len([o for o in bpy.data.objects if o.type == 'LIGHT' and not o.get(TYPE)])))
    index = max(used) + 1 if used else base
    return f"{lst}.{field}[{max(index, base)}]"


def list_floor(cat):
    """The first index of the kit's shading-node list ``cat`` ("shader" / "texture" / "utility", the kit's own
    numbering: shaders from 0 = Maya's shaders[6]) past the Arnold nodes in that list."""
    if cat not in ("shader", "texture", "utility"):
        return 0
    lst, field, base = _LISTS[cat]
    used = [-1]
    for n in all_nodes():
        p = n.meta(LIST)
        if isinstance(p, str) and p.startswith(f"{lst}.{field}["):
            used.append(int(p[len(lst) + len(field) + 2:-1]) - (6 if cat == "shader" else 0))
    return max(used) + 1


def _connect_raw(src, dst):
    """Record a connection (no checks)."""
    scene = _scene()
    if CONNS not in scene:
        scene[CONNS] = {}
    scene[CONNS][dst] = f"{_next_serial()}|{src}"


def conns():
    """[(serial, source plug, destination plug)] of the table, oldest first."""
    raw = _scene().get(CONNS)
    out = []
    if raw:
        for d, v in raw.items():
            s, _bar, src = str(v).partition("|")
            out.append((int(s), src, d))
    out.sort()
    return out


def _drop_conn(dst, keep=True):
    """Forget the connection into ``dst``; a multi element it fed stays (Maya keeps the element: ``keep``)."""
    raw = _scene().get(CONNS)
    if raw is not None and dst in raw:
        del raw[dst]
    if not keep:
        return
    n, a = _split(dst)
    node = find(n)
    m = ad.PLUG.match(a)
    if node is not None and m is not None and m.group(2) is not None:
        elem = f"{m.group(1)}[{m.group(2)}]"
        kept = node.meta(KEPT, []) or []
        if elem not in kept:
            node.set_meta(KEPT, list(kept) + [elem])


def _new_light_object(t, tname, sname):
    """The Blender object of an Arnold DAG node ``t``: transform ``tname``, shape ``sname``."""
    r11b = _r11b()
    r11b._object_mode()
    kind = {"aiAreaLight": 'AREA', "aiLightPortal": 'AREA', "aiPhotometricLight": 'POINT'}.get(t)
    if kind is not None:
        data = bpy.data.lights.new(sname, kind)
        if data.name != sname:
            data.name = sname
        ob = bpy.data.objects.new(tname, data)
        ob["allset_maya_light"] = t
    else:
        ob = bpy.data.objects.new(tname, None)
        ob.empty_display_type = 'SPHERE' if t == "aiSkyDomeLight" else 'PLAIN_AXES'
        ob["allset_shape_type"] = t
        ob["allset_shape_name"] = sname
    ob[TYPE] = t
    (bpy.context.collection or _scene().collection).objects.link(ob)
    _shim.new_rotation_mode(ob)
    _shim._view_layer()
    return ob


def create(t, name=None, how=None, select=True, transform=None, shape=None, parent=None):
    """A new Arnold node of type ``t``; ``how`` = the shadingNode flag (shader / texture / utility / light) or None
    (createNode). Returns the Node."""
    set_loaded(True)
    order = _next_serial()
    if ad.is_dag(t):
        taken = _taken()
        tname = transform or _next_name("transform", taken)
        sname = shape or (_unique(str(name)) if name else _next_name(t, taken | {tname}))
        ob = _new_light_object(t, tname, sname)
        if parent is not None:
            ob.parent = parent
        node = Node('shape', _shim.shape_of(ob), t, ob)
    elif ad.is_material(t):
        material = _material_mod()
        if t not in material.TYPES:
            material.TYPES[t] = (t, {})
        mat = material.new_material(t)
        if name and mat.name != str(name):
            mat.name = _unique(str(name))
        mat[TYPE] = t
        node = Node('mat', mat.name, t, mat)
    else:
        nm = _unique(str(name)) if name else _next_name(t)
        _r11b()._nodes(create=True)[nm] = {"type": t, "members": []}
        node = Node('data', nm, t, None)
    node.set_meta(ORDER, order)
    if how in _LISTS and how != "light":
        node.set_meta(LIST, _list_plug(how))
    if ad.is_light(t) and how in ("light", "locator"):
        node.set_meta(LIST, _list_plug("light"))
    if t == "aiImage":
        for attr, src in _CM_LINKS:
            _connect_raw(src, f"{node.name}.{attr}")
    node.set_meta(LIST_SERIAL, _next_serial())     # Maya lists the default-list connection after those
    if select:
        from . import cmds_nodes
        if node.kind == 'shape':
            _BASE["select"](node.name, replace=True)       # the kit's shape selection (ls -sl: the shape)
        else:
            cmds_nodes.select_nodes([node.name])
    _sync(node)
    return node


def transform_of(node):
    return node.owner if node.kind == 'shape' else None


def _sync(node):
    try:
        _build().sync(node)
    except Exception as ex:          # the Blender look never breaks a command
        print("arnold: sync failed for %s: %r" % (getattr(node, "name", node), ex))


def _sync_name(name):
    n = find(_split(name)[0])
    if n is not None:
        _sync(n)


# --- values ----------------------------------------------------------------------------------------------------------

class AttrError(RuntimeError):
    pass


def _key_of(node):
    return node.type if isinstance(node, Node) else node.key


def ref(node, attr):
    return ad.resolve(_key_of(node), attr)


def _default(node, r, key):
    """MtoA's value of an unset plug ``key`` (a new node's getAttr; a render-settings node's createOptions value)."""
    if isinstance(node, Node) and node.kind == 'data':
        g, _order = ad.globals_spec()
        spec = g.get(node.name)
        if spec is not None and spec["type"] == node.type and key in spec["set"]:
            return spec["set"][key]
    if "v" in r:
        return r["v"]
    return r.get("d")


def _stored(node, key):
    st = node.store()
    if key in st:
        return _plain(st[key])
    return KeyError


def _source_value(src, rf):
    """getAttr of a connected plug: its source plug's value (an Arnold node's, or the kit's for a Maya plug)."""
    sn, sa = _split(src)
    other = find(sn)
    try:
        if other is not None:
            srf = ref(other, sa)
            if srf is None:
                return KeyError
            if srf.compound or srf.rec.get("at") == "message":
                return KeyError
            return output_value(other, srf)
        v = _BASE["getAttr"](src)
    except (RuntimeError, ValueError, TypeError):
        return KeyError
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple):
        return KeyError
    return v


def output_value(node, rf):
    """An Arnold node's output plug: a shader's outColor follows its colour x weight (what Maya's swatch / viewport
    compute reports), any other plug its value."""
    if node.kind == 'mat' and rf.rec.get("p") == "outColor":
        i = (rf.rec and ad.rec(node.type, "outColor") or {}).get("ch", []).index(rf.leaf)
        for colour, weight in (("baseColor", "base"), ("KdColor", "Kd"), ("color", None)):
            if ref(node, colour) is not None:
                c = leaf_value(node, ref(node, ref(node, colour).children()[i]))
                w = leaf_value(node, ref(node, weight)) if weight and ref(node, weight) is not None else 1.0
                return float(c) * float(w)
    return leaf_value(node, rf)


def leaf_value(node, rf_or_name):
    """Value of a non-compound plug (stored, the connected source's value, or the default)."""
    rf = rf_or_name if isinstance(rf_or_name, ad.Ref) else ref(node, rf_or_name)
    src = _source_of(f"{node.name}.{rf.name}") if rf.rec.get("at") != "message" else None
    if src is not None:
        v = _source_value(src, rf)
        if v is not KeyError:
            return ad.cast(rf.rec, v)
    v = _stored(node, rf.name)
    if v is not KeyError:
        return ad.cast(rf.rec, v)
    if rf.index is not None:
        d = rf.rec.get("d")
        return ad.cast(rf.rec, d if not isinstance(d, list) else d[0]) if d is not None else None
    return _default(node, rf.rec, rf.name)


def _err(text):
    raise RuntimeError(text)


def get_value(node, attr, plug_text):
    rf = ref(node, attr)
    if rf is None:
        _err(f"getAttr: No object matches name: {plug_text}")
    r = rf.rec
    if r.get("at") == "message":
        _err("getAttr: Message attributes have no data values.")
    if rf.multi_whole:
        idx = multi_indices(node, rf)
        kids = r.get("ch") or []
        if idx and any((ad.rec(_key_of(node), k) or {}).get("at") == "message" for k in kids):
            _err("getAttr: Message attributes have no data values.")
        if not idx:
            if "e" in r:
                _err("getAttr: " + r["e"])
            return _plain(r.get("v"))
        out = []
        for i in idx:
            sub = ad.resolve(_key_of(node), f"{rf.base}[{i}]")
            if sub.compound:
                out.append(tuple(leaf_value(node, c) for c in [ad.resolve(_key_of(node), k) for k in sub.children()]))
            else:
                out.append(leaf_value(node, sub))
        return out
    if rf.compound:
        kids = [ad.resolve(_key_of(node), k) for k in rf.children()]
        if any(k.rec.get("at") == "message" for k in kids):
            _err("getAttr: Message attributes have no data values.")
        if rf.index is None and rf.child is None and "v" not in r and "e" in r:
            _err("getAttr: " + r["e"])
        whole = _source_of(f"{node.name}.{rf.name}")
        if whole is not None:
            vals = _compound_source(whole, len(kids))
            if vals is not None:
                return [tuple(ad.cast(k.rec, v) for k, v in zip(kids, vals))]
        return [tuple(leaf_value(node, k) for k in kids)]
    if rf.index is None and rf.child is not None and ad.rec(_key_of(node), rf.base).get("m"):
        _err(f"getAttr: No object matches name: {plug_text}")
    if rf.index is None and "e" in r and "v" not in r and _stored(node, rf.name) is KeyError:
        _err("getAttr: " + r["e"])
    return leaf_value(node, rf)


def _mesh_bbox_value(shape, rf):
    """boundingBoxMin / Max / Size / Center (and X / Y / Z) of mesh shape ``shape`` in Maya's object space."""
    try:
        ob = _shim._object(shape)
    except (RuntimeError, ValueError):
        return None
    if ob is None or ob.type != 'MESH' or not ob.data.vertices:
        return None
    from . import cmds_shim
    k = cmds_shim.linear_factor() or 1.0
    try:
        up_y = bool(_shim._axes.on())       # Maya Y-up axes on (the kit's Up Axis Y)
    except AttributeError:
        up_y = False
    pts = []
    for v in ob.data.vertices:
        x, y, z = v.co
        pts.append((x / k, z / k, -y / k) if up_y else (x / k, y / k, z / k))
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    vals = {"boundingBoxMin": lo, "boundingBoxMax": hi, "boundingBoxSize": [hi[i] - lo[i] for i in range(3)],
            "boundingBoxCenter": [(hi[i] + lo[i]) / 2 for i in range(3)]}
    leaf = rf.leaf
    for base, v in vals.items():
        if leaf == base:
            return [tuple(v)]
        if leaf.startswith(base) and leaf[len(base):] in ("X", "Y", "Z"):
            return v["XYZ".index(leaf[len(base):])]
    return None


def _compound_source(src, n):
    sn, sa = _split(src)
    other = find(sn)
    try:
        if other is not None:
            srf = ref(other, sa)
            if srf is None or not srf.compound:
                return None
            return [output_value(other, ref(other, k)) for k in srf.children()][:n]
        v = _BASE["getAttr"](src)
    except (RuntimeError, ValueError, TypeError):
        return None
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], tuple):
        return list(v[0])[:n]
    return None


def multi_indices(node, rf):
    found = set()
    for key in list(node.store().keys()):
        m = ad.PLUG.match(key)
        if m and m.group(1) == rf.base and m.group(2) is not None:
            found.add(int(m.group(2)))
    owner = node.name
    for _s, src, dst in conns():
        for plug in (src, dst):
            n, a = _split(plug)
            if n == owner:
                m = ad.PLUG.match(a)
                if m and m.group(1) == rf.base and m.group(2) is not None:
                    found.add(int(m.group(2)))
    removed = set(_plain(node.store().get("__removed__", [])) or [])
    found |= {i for i in (rf.rec.get("mi") or []) if f"{rf.base}[{i}]" not in removed}
    if isinstance(node, Node):
        for elem in node.meta(KEPT, []) or []:
            m = ad.PLUG.match(elem)
            if m and m.group(1) == rf.base:
                found.add(int(m.group(2)))
    return sorted(i for i in found if f"{rf.base}[{i}]" not in removed)


def _fmt(v):
    return "%g" % v


def _check_range(node, rf, v, plug_text):
    r = rf.rec
    k = ad.kind_of(r)
    if k in ("string", "message"):
        return
    try:
        x = float(v)
    except (TypeError, ValueError):
        _err(f"setAttr: Error reading data element number 1: {v}")
    if "max" in r and not isinstance(r["max"], list) and x > float(r["max"]) + 1e-9:
        _err(f"setAttr: Cannot set the attribute '{plug_text}' past its maximum value of {_fmt(r['max'])}.")
    if "min" in r and not isinstance(r["min"], list) and x < float(r["min"]) - 1e-9:
        _err(f"setAttr: Cannot set the attribute '{plug_text}' below its minimum value of {_fmt(r['min'])}.")


def _source_of(plug):
    raw = _scene().get(CONNS)
    if raw is None:
        return None
    v = raw.get(plug)
    return str(v).partition("|")[2] if v is not None else None


def set_value(node, attr, values, plug_text, typ=None):
    rf = ref(node, attr)
    if rf is None:
        _err(f"setAttr: No object matches name: {plug_text}")
    r = rf.rec
    vals = list(_flatten(values))
    if r.get("w") == 0 and r.get("at") != "message":
        _err(f"setAttr: The attribute '{plug_text}' is an output and cannot be set.")
    for p in [rf.name] + (rf.children() if rf.compound else []):
        if _source_of(f"{node.name}.{p}") is not None:
            _err(f"setAttr: The attribute '{plug_text}' is locked or connected and cannot be modified.")
    st = node.store(create=True)
    if rf.compound:
        kids = rf.children()
        alpha = ref(node, rf.name + "A") if rf.index is None and rf.child is None else None
        if len(vals) == len(kids) + 1 and alpha is not None and not alpha.compound:
            vals = vals[:len(kids)]             # MtoA's RGBA colour: Maya sets R G B, <name>A stays
        if len(vals) != len(kids):
            _err(f"setAttr: Error reading data element number {len(vals) + 1}")
        for k, v in zip(kids, vals):
            krf = ref(node, k)
            _check_range(node, krf, v, f"{node.name}.{k}")
        for k, v in zip(kids, vals):
            st[k] = ad.cast(ref(node, k).rec, v)
        return
    if rf.multi_whole:
        _err(f"setAttr: '{plug_text}' is a multi attribute: give an element")
    if len(vals) != 1:
        _err(f"setAttr: Error reading data element number 2")
    v = vals[0]
    k = "string" if r.get("at") == "typed" and rf.index is not None else ad.kind_of(r)   # a string multi element
    if k == "string":
        if typ != "string":
            _err(f"setAttr: Error reading data element number 1: {v}")
        st[rf.name] = "" if v is None else str(v)
        return
    if isinstance(v, str):
        _err(f"setAttr: Error reading data element number 1: {v}")
    _check_range(node, rf, v, plug_text)
    st[rf.name] = ad.cast(r, v)
    removed = _plain(st.get("__removed__", [])) or []
    elem = f"{rf.base}[{rf.index}]" if rf.index is not None else None
    if elem and elem in removed:
        st["__removed__"] = [x for x in removed if x != elem]


def attr_names(node, keyable=False):
    s = ad.spec(_key_of(node))
    return list(s["key"] if keyable else s["all"])


# --- commands: creation ----------------------------------------------------------------------------------------------

def _shadingNode(*args, **kwargs):
    types = [str(t) for t in _flatten(args)]
    if types == ["volumeLight"] and (kwargs.get("asLight") or kwargs.get("al")) and \
            set(kwargs) <= {"asLight", "al"}:
        _r11b().CreateVolumeLight()       # Create > Lights > Volume Light: volumeLightN (shadingNode -asLight)
        sel = _shim._selection()
        return sel[0].name if sel else None
    if len(types) != 1 or not ad.is_type(types[0]):
        return _BASE["shadingNode"](*args, **kwargs)
    f = _Flags("shadingNode", kwargs)
    how = None
    for flag, short, kind in (("asShader", None, "shader"), ("asTexture", "at", "texture"),
                              ("asUtility", "au", "utility"), ("asLight", "al", "light"),
                              ("asRendering", "ar", None), ("asPostProcess", "app", None)):
        if f.get(flag, short, False):
            how = kind
    f.get("isColorManaged", "icm", False)
    f.get("shared", "s", False)
    name = f.get("name", "n")
    skip = f.get("skipSelect", "ss", False)
    f.done()
    t = types[0]
    node = create(t, name, how or "utility", select=not skip)
    if node.kind == 'shape':
        return node.owner.name
    return node.name


def _createNode(*args, **kwargs):
    types = [str(t) for t in _flatten(args)]
    if len(types) != 1 or not ad.is_type(types[0]):
        return _BASE["createNode"](*args, **kwargs)
    f = _Flags("createNode", kwargs)
    name = f.get("name", "n")
    parent = f.get("parent", "p")
    skip = f.get("skipSelect", "ss", False)
    f.get("shared", "s", False)
    f.done()
    pob = bpy.data.objects.get(str(parent).rsplit("|", 1)[-1]) if parent else None
    node = create(types[0], name, None, select=not skip)
    if pob is not None and node.kind == 'shape':
        node.owner.parent = pob
    return node.name


# --- commands: attributes ----------------------------------------------------------------------------------------------

def _target(plug_text):
    """(Node / ExtNode, attribute) of a plug text that belongs to this module, else (None, None)."""
    node, attr = _split(plug_text)
    if not attr:
        return None, None
    n = find(node)
    if n is not None:
        return n, attr
    e = find_ext(node)
    if e is not None and ad.resolve(e.key, attr) is not None:
        return e, attr
    return None, None


def _getAttr(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        return _BASE["getAttr"](*args, **kwargs)
    node, attr = _target(names[0])
    if node is None:
        found = find(_split(names[0])[0])
        if found is not None and _split(names[0])[1]:
            _err(f"getAttr: No object matches name: {names[0]}")
        return _BASE["getAttr"](*args, **kwargs)
    kw = dict(kwargs)
    typ = kw.pop("type", kw.pop("typ", False))
    mi = kw.pop("multiIndices", kw.pop("mi", False))
    kw.pop("silent", None)
    kw.pop("sl", None)
    kw.pop("asString", kw.pop("asr", None))
    t = kw.pop("time", kw.pop("t", None))
    if kw:
        raise TypeError(f"getAttr: Invalid flag '{next(iter(kw))}'")
    rf = ref(node, attr)
    if rf is None:
        _err(f"getAttr: No object matches name: {names[0]}")
    if isinstance(node, Node) and node.type == "aiMeshLight" and rf.base.startswith("boundingBox") and not mi \
            and not typ:
        mesh = _source_of(f"{node.name}.inMesh")
        if mesh is not None:          # Maya: the light's bounding box is its mesh's
            v = _mesh_bbox_value(_split(mesh)[0], rf)
            if v is not None:
                return v
    if mi:
        if not rf.rec.get("m") or rf.index is not None:
            _err(f"getAttr: '{names[0]}' is not a multi attribute")
        return multi_indices(node, rf) or None
    if typ:
        if rf.multi_whole:
            return ad.kind_of(rf.rec)
        return ad.kind_of(rf.rec)
    del t
    return get_value(node, attr, names[0])


def _setAttr(*args, **kwargs):
    flat = list(_flatten(args))
    if not flat:
        return _BASE["setAttr"](*args, **kwargs)
    node, attr = _target(str(flat[0]))
    if node is None:
        return _BASE["setAttr"](*args, **kwargs)
    kw = dict(kwargs)
    typ = kw.pop("type", kw.pop("typ", None))
    for flag in ("lock", "l", "keyable", "k", "channelBox", "cb", "clamp", "c", "size", "s", "alteredValue",
                 "av", "caching", "ca"):
        kw.pop(flag, None)
    if kw:
        raise TypeError(f"setAttr: Invalid flag '{next(iter(kw))}'")
    if len(flat) == 1:
        return None                  # setAttr -lock / -keyable only
    values = flat[1:]
    if typ in ("double3", "float3", "double2", "float2", "double", "float", "long", "short", "bool", "byte"):
        typ = None
    set_value(node, attr, values, str(flat[0]), typ)
    if isinstance(node, Node):
        _sync(node)
    else:
        _sync_ext(node)
    return None


def _sync_ext(ext_node):
    try:
        _build().sync_ext(ext_node)
    except Exception as ex:
        print("arnold: ext sync failed for %s: %r" % (ext_node.name, ex))


def _listAttr(*args, **kwargs):
    names = [str(n) for n in _flatten(args)] or [n for n in (_shim.ls(sl=True) or [])]
    nodes = [find(n) for n in names]
    exts = [None if n is not None else find_ext(nm) for nm, n in zip(names, nodes)]
    if not names or all(n is None and e is None for n, e in zip(nodes, exts)):
        return _BASE["listAttr"](*args, **kwargs)
    kw = dict(kwargs)
    keyable = kw.pop("keyable", kw.pop("k", False))
    user = kw.pop("userDefined", kw.pop("ud", False))
    pattern = kw.pop("string", kw.pop("st", None))
    out = []
    for nm, n, e in zip(names, nodes, exts):
        if n is None:
            try:
                base = _BASE["listAttr"](nm, **kwargs) or []
            except (RuntimeError, ValueError):
                base = []                # a node the kit's listAttr doesn't know (a script's shading group)
            if user:
                out += base
                continue
            extra = attr_names(e, keyable)
            if pattern is not None:
                pats = pattern if isinstance(pattern, (list, tuple)) else [pattern]
                extra = [a for a in extra if any(fnmatch.fnmatchcase(a, p) for p in pats)]
            out += base + [a for a in extra if a not in base]
            continue
        if kw:
            raise TypeError(f"listAttr: Invalid flag '{next(iter(kw))}'")
        if user:
            continue
        listed = attr_names(n, keyable)
        if pattern is not None:
            pats = pattern if isinstance(pattern, (list, tuple)) else [pattern]
            listed = [a for a in listed if any(fnmatch.fnmatchcase(a, p) for p in pats)]
        out += listed
    return out or None


_AQ_FLAGS = {"exists": "ex", "shortName": "sn", "longName": "ln", "attributeType": "at", "minExists": "mne",
             "maxExists": "mxe", "minimum": "min", "maximum": "max", "softMinExists": "sme", "softMaxExists": "sxe",
             "softMin": "smn", "softMax": "smx", "listEnum": "le", "keyable": "k", "readable": "r", "writable": "w",
             "connectable": "c", "hidden": "h", "multi": "m", "listChildren": "lc", "listParent": "lp",
             "usedAsColor": "uac", "listDefault": "ld", "niceName": "nn", "typeExact": "tex", "type": "typ",
             "numberOfChildren": "nc", "storable": "s", "internal": "i", "indexMatters": "im",
             "categories": "ct", "rangeExists": "re", "range": "r", "softRange": "s", "affectsAppearance": "aa",
             "usesMultiBuilder": "umb", "indeterminant": "idt", "channelBox": "ch"}


def _attributeQuery(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    kw = dict(kwargs)
    node_name = kw.get("node", kw.get("n"))
    if len(names) != 1 or node_name is None:
        return _BASE["attributeQuery"](*args, **kwargs)
    node = find(node_name)
    if node is None:
        e = find_ext(node_name)
        if e is None or ad.resolve(e.key, names[0]) is None:
            return _BASE["attributeQuery"](*args, **kwargs)
        node = e
    kw.pop("node", None)
    kw.pop("n", None)
    if len(kw) != 1:
        raise TypeError("attributeQuery: give one query flag")
    flag = next(iter(kw))
    long = next((k for k, v in _AQ_FLAGS.items() if flag in (k, v)), None)
    rf = ref(node, names[0])
    if long == "exists":
        return rf is not None
    if rf is None:
        _err(f"attributeQuery: No attribute named {names[0]}")
    r = rf.rec
    leaf = rf.leaf
    if long == "shortName":
        return r.get("sn") or leaf
    if long == "longName":
        return ad.real_name(_key_of(node), leaf)
    if long == "attributeType":
        return r.get("at")
    if long in ("minExists", "maxExists", "softMinExists", "softMaxExists"):
        return {"minExists": "min", "maxExists": "max", "softMinExists": "smin", "softMaxExists": "smax"}[long] in r
    if long in ("minimum", "maximum", "softMin", "softMax"):
        key = {"minimum": "min", "maximum": "max", "softMin": "smin", "softMax": "smax"}[long]
        if key not in r:
            return None
        v = r[key]
        return [float(x) for x in v] if isinstance(v, list) else [float(v)]
    if long == "listEnum":
        return [r["en"]] if "en" in r else None
    if long in ("keyable", "hidden", "multi", "usedAsColor"):
        return bool(r.get({"keyable": "k", "hidden": "h", "multi": "m", "usedAsColor": "col"}[long]))
    if long in ("readable", "writable", "connectable"):
        return r.get({"readable": "r", "writable": "w", "connectable": "c"}[long], 1) != 0
    if long == "listChildren":
        return list(r["ch"]) if r.get("ch") else None
    if long == "listParent":
        return [r["p"]] if r.get("p") else None
    if long == "numberOfChildren":
        return len(r.get("ch") or [])
    if long == "listDefault":
        d = r.get("d")
        if d is None:
            return None
        return [float(x) for x in d] if isinstance(d, list) else [float(d)]
    if long == "niceName":
        import re as _re
        words = _re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", leaf.replace("_", " "))
        return " ".join(w[:1].upper() + w[1:] for w in words.split())
    raise TypeError(f"attributeQuery: Invalid flag '{flag}'")


def _nodeType(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1:
        node = find(_split(names[0])[0])
        if node is not None:
            f = _Flags("nodeType", kwargs)
            inh = f.get("inherited", "i", False)
            f.get("apiType", "api", False)
            derived = f.get("derived", "d", False)
            is_type = f.get("isTypeName", "itn", False)
            f.done()
            if is_type or derived:
                return _BASE["nodeType"](*args, **kwargs)
            return list(ad.spec(node.type)["inh"]) if inh else node.type
    return _BASE["nodeType"](*args, **kwargs)


def getClassification(*args, **kwargs):
    """``getClassification <type>``: the classification string of an MtoA node type (a one-element list)."""
    f = _Flags("getClassification", kwargs)
    f.get("satisfies", "sat")
    f.done()
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("getClassification: give one node type")
    if ad.is_type(names[0]):
        return ad.classification(names[0])
    from . import cmds_material_ops
    if names[0] in cmds_material_ops.ATTRS:
        return ["drawdb/shader/surface/%s:shader/surface:swatch/mayaSwatchGen" % names[0]]
    return [""]


def _objExists(name, **kwargs):
    if not kwargs:
        node, attr = _split(name)
        n = find(node)
        if n is not None:
            return not attr or ref(n, attr) is not None
        if attr:
            e = find_ext(node)
            if e is not None and ad.resolve(e.key, attr) is not None:
                return True
    return _BASE["objExists"](name, **kwargs)


def _ordered(nodes):
    return sorted(nodes, key=lambda n: (n.meta(ORDER, 0) or 0, n.name))


def _ls(*args, **kwargs):
    names = list(_flatten(args))
    typ = kwargs.get("type", kwargs.get("typ"))
    lights = kwargs.get("lights", kwargs.get("lt"))
    texs = kwargs.get("textures", kwargs.get("tex"))
    mine = all_nodes() if (typ is not None or lights or texs or kwargs.get("materials") or kwargs.get("mat")) \
        else []
    if typ is not None and not names and set(kwargs) <= {"type", "typ"}:
        typs = [typ] if isinstance(typ, str) else list(typ)
        ai = [t for t in typs if ad.is_type(t) or t in ("THdependNode", "THlocatorShape", "THsurfaceShape")]
        rest = [t for t in typs if t not in ai]
        out = []
        if rest:
            base = _BASE["ls"](type=rest if len(rest) > 1 else rest[0]) or []
            drop = {n.name for n in mine}
            if any(t in ("light", "locator", "shape", "dagNode") for t in rest):
                base = [b for b in base if b not in drop or any(t in ad.spec(find(b).type)["inh"] for t in rest)]
            out += base
        for n in _ordered(mine):
            if any(t == n.type or t in ad.spec(n.type)["inh"] for t in ai) and n.name not in out:
                out.append(n.name)
        if len(typs) > 1:
            out = sorted(out)
        return out
    res = _BASE["ls"](*args, **kwargs)
    if not names and not kwargs and isinstance(res, list):
        res = res + [n for n in sorted(_data_nodes()) if n not in res]
    if lights and isinstance(res, list):
        drop = {n.name for n in mine if n.kind == 'shape'}
        res = [r for r in res if str(r).rsplit("|", 1)[-1] not in drop]
    if texs and not names:
        res = list(res or [])
        for n in _ordered(mine):
            if ad.is_texture_class(n.type) and n.name not in res:
                res.append(n.name)
        if kwargs.get("selection") or kwargs.get("sl"):
            from . import cmds_nodes
            sel = set(cmds_nodes.extra_selection())
            res = [r for r in res if r in sel or bpy.data.objects.get(r) is not None]
    return res


def _delete(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    mine = [find(n) for n in names]
    if not any(mine):
        out = _BASE["delete"](*args, **kwargs)
        _drop_conns_of(names)
        return out
    rest = []
    gone = {n.name for n in mine if n is not None}
    for _s, src, dst in conns():           # a plug the deleted node fed keeps its last value (Maya)
        if _split(src)[0] in gone and _split(dst)[0] not in gone:
            _keep_value(dst)
    for nm, n in zip(names, mine):
        if n is None:
            rest.append(nm)
            continue
        delete_node(n)
    _drop_conns_of([n.name for n in mine if n is not None])
    return _BASE["delete"](rest, **kwargs) if rest else None


def delete_node(n):
    if n.kind == 'data':
        nodes = _r11b()._nodes()
        if n.name in nodes:
            del nodes[n.name]
    elif n.kind == 'mat':
        bpy.data.materials.remove(n.owner)
    else:
        ob = n.owner
        data = ob.data
        bpy.data.objects.remove(ob)
        if data is not None and data.users == 0:
            try:
                bpy.data.lights.remove(data)
            except (TypeError, ReferenceError):
                pass
    try:
        _build().on_delete(n)
    except Exception as ex:
        print("arnold: delete hook failed: %r" % (ex,))


def _drop_conns_of(names):
    names = {str(n).rsplit("|", 1)[-1] for n in names}
    raw = _scene().get(CONNS)
    if not raw:
        return
    for _s, src, dst in conns():
        if _split(src)[0] in names or _split(dst)[0] in names:
            _drop_conn(dst)


def _rename(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) == 2 and not kwargs:
        n = find(names[0])
        if n is not None and n.kind != 'shape':
            new = _unique(names[1])
            if n.kind == 'data':
                nodes = _r11b()._nodes()
                rec = _plain(nodes[n.name])
                del nodes[n.name]
                nodes[new] = rec
            else:
                n.owner.name = new
                new = n.owner.name
            _rename_conns(n.name, new)
            return new
    old_name = names[0].rsplit("|", 1)[-1] if names else None
    out = _BASE["rename"](*args, **kwargs)
    if old_name and isinstance(out, str):
        _rename_conns(old_name, out.rsplit("|", 1)[-1])
    return out


def _rename_conns(old, new):
    raw = _scene().get(CONNS)
    if not raw or old == new:
        return
    rows = conns()
    for _s, src, dst in rows:
        _drop_conn(dst, keep=False)
    for s, src, dst in rows:
        sn, sa = _split(src)
        dn, da = _split(dst)
        src = f"{new}.{sa}" if sn == old else src
        dst = f"{new}.{da}" if dn == old else dst
        _scene()[CONNS][dst] = f"{s}|{src}"


def removeMultiInstance(*args, **kwargs):
    """``removeMultiInstance plug[i] [-b]``: the element's values and connections go (an Arnold node's multi)."""
    f = _Flags("removeMultiInstance", kwargs)
    f.get("break", "b", False)
    f.done()
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        raise RuntimeError("removeMultiInstance: give one plug")
    node, attr = _target(names[0])
    if node is None:
        raise RuntimeError(f"removeMultiInstance: No object matches name: {names[0]}")
    rf = ref(node, attr)
    if rf is None or rf.index is None:
        raise RuntimeError(f"removeMultiInstance: '{names[0]}' is not a multi element")
    elem = f"{rf.base}[{rf.index}]"
    st = node.store(create=True)
    for k in [k for k in st.keys() if k == elem or k.startswith(elem + ".")]:
        del st[k]
    removed = _plain(st.get("__removed__", [])) or []
    if elem not in removed:
        st["__removed__"] = removed + [elem]
    for _s, src, dst in conns():
        for p in (src, dst):
            n, a = _split(p)
            if n == node.name and (a == elem or a.startswith(elem + ".")):
                _drop_conn(dst, keep=False)
    if isinstance(node, Node):
        node.set_meta(KEPT, [k for k in (node.meta(KEPT, []) or []) if k != elem])
        _sync(node)
    return None


# --- connections -------------------------------------------------------------------------------------------------------

def _is_sg(name):
    name = str(name).rsplit("|", 1)[-1]
    try:
        from . import cmds_shading_nodes
        if name in cmds_shading_nodes._sg_names() or name == "initialShadingGroup":
            return True
    except Exception:
        pass
    try:
        return _BASE["nodeType"](name) == "shadingEngine"
    except (RuntimeError, ValueError, TypeError):
        return False


def _canon(plug_text, cmd):
    """(owner Node / ExtNode / None, canonical plug text, Ref or None) of a plug for connections."""
    node, attr = _split(plug_text)
    n = find(node)
    if n is not None:
        rf = ref(n, attr)
        if rf is None:
            _err(f"{cmd}: No attribute '{attr}' on {node}" if cmd != "connectAttr" else
                 f"The attribute '{plug_text}' cannot be found.")
        return n, f"{n.name}.{rf.name}", rf
    e = find_ext(node)
    if e is not None:
        rf = ad.resolve(e.key, attr)
        if rf is not None:
            return e, f"{node}.{rf.name}", rf
    return None, str(plug_text).rsplit("|", 1)[-1], None


def _mine(src, dst):
    """Does a connection belong to this module's table?"""
    sn, _sa = _split(src)
    dn, _da = _split(dst)
    if find(sn) is not None or find(dn) is not None:
        return True
    for nm, plug in ((sn, src), (dn, dst)):
        e = find_ext(nm)
        if e is not None and ad.resolve(e.key, _split(plug)[1]) is not None:
            return True
    return False


def _next_index(node_name, rf):
    taken = set()
    for _s, src, dst in conns():
        for p in (src, dst):
            n, a = _split(p)
            m = ad.PLUG.match(a)
            if n == node_name and m and m.group(1) == rf.base and m.group(2) is not None:
                taken.add(int(m.group(2)))
    i = 0
    while i in taken:
        i += 1
    return i


def _connectAttr(*args, **kwargs):
    plugs = [str(a) for a in _flatten(args)]
    if len(plugs) != 2 or not _mine(plugs[0], plugs[1]):
        return _BASE["connectAttr"](*args, **kwargs)
    src, dst = plugs
    dnode, dattr = _split(dst)
    snode = find(_split(src)[0])
    if _split(dst)[1] in ("surfaceShader", "ss") and snode is not None and snode.kind == 'mat' and _is_sg(dnode):
        out = _BASE["connectAttr"](f"{snode.name}.outColor", dst, **kwargs)
        _sync(snode)
        return out
    f = _Flags("connectAttr", kwargs)
    force = f.get("force", "f", False)
    f.get("lock", "l", False)
    na = f.get("nextAvailable", "na", False)
    f.get("referenceDest", "rd")
    f.done()
    sown, scanon, srf = _canon(src, "connectAttr")
    down, dcanon, drf = _canon(dst, "connectAttr")
    if sown is None and srf is None:
        stype = _maya_type(_split(src)[0])
        if stype is None:
            _err(f"connectAttr: No object matches name: {src}")
    if down is None and _maya_type(dnode) is None:
        _err(f"connectAttr: No object matches name: {dst}")
    if drf is not None:
        if drf.rec.get("w") == 0 and drf.rec.get("at") != "message":
            _err(f"connectAttr: The attribute '{dst}' is an output and cannot be a destination.")
        if na and drf.rec.get("m"):
            if drf.index is None:
                dcanon = f"{down.name}.{drf.base}[{_next_index(down.name, drf)}]"
            else:
                print(f"Warning: Can't specify -na when connecting attribute '{scanon}' to '{dcanon}'.")
    if srf is not None and drf is not None:
        s_comp = len(srf.rec.get("ch") or []) if srf.compound else 0
        d_comp = len(drf.rec.get("ch") or []) if drf.compound else 0
        if (s_comp and not d_comp and drf.rec.get("at") != "message") or (d_comp and not s_comp and
                                                                          srf.rec.get("at") != "message"):
            if not (drf.rec.get("at") == "message" or srf.rec.get("at") == "message"):
                _err(f"connectAttr: The attribute '{scanon}' cannot be connected to '{dcanon}'.")
    current = _source_of(dcanon)
    if current is not None and not force:
        _err(f"connectAttr: The destination attribute '{dcanon}' is already connected.")
    if current is not None:
        _drop_conn(dcanon)
    _connect_raw(scanon, dcanon)
    for owner in (sown, down):
        if isinstance(owner, Node):
            _sync(owner)
        elif isinstance(owner, ExtNode):
            _sync_ext(owner)
    if down is None:
        _sync_dest(dcanon)
    return f"Connected {scanon} to {dcanon}."


def _sync_dest(dst):
    try:
        _build().sync_dest(dst)
    except Exception as ex:
        print("arnold: sync of %s failed: %r" % (dst, ex))


def _matching(plug, rows_plug):
    """Is stored plug ``rows_plug`` ``plug`` or one of its children / elements?"""
    return rows_plug == plug or rows_plug.startswith(plug + ".") or rows_plug.startswith(plug + "[")


def _disconnectAttr(*args, **kwargs):
    plugs = [str(a) for a in _flatten(args)]
    if len(plugs) != 2 or not _mine(plugs[0], plugs[1]):
        if len(plugs) == 1 and find(_split(plugs[0])[0]) is not None:
            for _s, src, dst in conns():
                if _matching(plugs[0], dst) or _matching(plugs[0], src):
                    _drop_conn(dst)
            _sync_name(plugs[0])
            return None
        return _BASE["disconnectAttr"](*args, **kwargs)
    _sown, scanon, _srf = _canon(plugs[0], "disconnectAttr")
    _down, dcanon, _drf = _canon(plugs[1], "disconnectAttr")
    found = [d for _s, s, d in conns() if (d == dcanon or _matching(dcanon, d)) and (s == scanon or
                                                                                    _matching(scanon, s))]
    if not found:
        sg = _split(plugs[1])
        if sg[1] in ("surfaceShader", "ss") and _is_sg(sg[0]):
            return _BASE["disconnectAttr"](*args, **kwargs)
        _err(f"disconnectAttr: There is no connection from '{scanon}' to '{dcanon}' to disconnect.")
    for d in found:
        _keep_value(d)
        _drop_conn(d)
    for n in (_sown, _down):
        if isinstance(n, Node):
            _sync(n)
    if _down is None:
        _sync_dest(dcanon)
    return f"Disconnect {scanon} from {dcanon}."


def _keep_value(dst):
    """Maya keeps a disconnected plug at the value its source last gave it."""
    n, a = _split(dst)
    node = find(n)
    if node is None:
        return
    rf = ref(node, a)
    if rf is None or rf.rec.get("at") == "message":
        return
    try:
        if rf.compound:
            vals = get_value(node, a, dst)[0]
            st = node.store(create=True)
            for k, v in zip(rf.children(), vals):
                st[k] = v
        elif rf.key is not None:
            node.store(create=True)[rf.name] = leaf_value(node, rf)
    except (RuntimeError, TypeError, ValueError):
        pass


def _isConnected(*args, **kwargs):
    plugs = [str(a) for a in _flatten(args)]
    if len(plugs) != 2 or not _mine(plugs[0], plugs[1]):
        return _BASE["isConnected"](*args, **kwargs)
    try:
        _sown, scanon, _srf = _canon(plugs[0], "isConnected")
        _down, dcanon, _drf = _canon(plugs[1], "isConnected")
    except RuntimeError:
        return False
    for _s, s, d in conns():
        if d == dcanon and s == scanon:
            return True
    sg = _split(plugs[1])
    if sg[1] in ("surfaceShader", "ss") and _is_sg(sg[0]):
        return _BASE["isConnected"](*args, **kwargs)
    return False


def _sg_pairs(node):
    """(own plug, other plug, serial) rows of a material's shading groups (kit-side assignment)."""
    from . import cmds_material_ops
    try:
        groups = cmds_material_ops._material_groups(node.owner)
    except Exception:
        groups = []
    return [(f"{node.name}.outColor", f"{g}.surfaceShader", 10 ** 9 + i, "out") for i, g in enumerate(groups)]


def node_rows(name, src=True, dst=True):
    """[(own plug, other plug)] of node ``name`` (or one plug of it), Maya's listConnections -c order."""
    node, attr = _split(name)
    n = find(node)
    rows = []                 # (own plug, other plug, serial, direction)
    if n is not None:
        lst = n.meta(LIST)
        if isinstance(lst, str) and dst:
            own = "lightData" if lst.startswith("lightList1.") and ref(n, "lightData") is not None else "message"
            rows.append((f"{n.name}.{own}", lst, n.meta(LIST_SERIAL, 0) or n.meta(ORDER, 0) or 0, "out"))
        if n.kind == 'mat' and dst:
            rows += _sg_pairs(n)
    for s, sp, dp in conns():
        if src and _split(dp)[0] == node:
            rows.append((dp, sp, s, "in"))
        if dst and _split(sp)[0] == node:
            rows.append((sp, dp, s, "out"))
    if attr:
        canon = attr
        if n is not None:
            rf = ref(n, attr)
            canon = rf.name if rf is not None else attr
        else:
            e = find_ext(node)
            rf = ad.resolve(e.key, attr) if e is not None else None
            canon = rf.name if rf is not None else attr
        rows = [r for r in rows if _matching(f"{node}.{canon}", r[0])]
    # plugs in the order they were first connected; a plug's source first, then its destinations newest first
    first = {}
    for own, _o, s, _d in rows:
        first[own] = min(first.get(own, s), s)
    rows.sort(key=lambda r: (first[r[0]], r[0], 0 if r[3] == "in" else 1, -r[2]))
    return [(own, other) for own, other, _s, _d in rows]


def _listConnections(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1:
        return _BASE["listConnections"](*args, **kwargs)
    node, attr = _split(names[0])
    n = find(node)
    kw = dict(kwargs)
    src = kw.pop("source", kw.pop("s", True))
    dst = kw.pop("destination", kw.pop("d", True))
    plugs = kw.pop("plugs", kw.pop("p", False))
    pairs = kw.pop("connections", kw.pop("c", False))
    typ = kw.pop("type", kw.pop("t", None))
    kw.pop("skipConversionNodes", kw.pop("scn", None))
    kw.pop("shapes", kw.pop("sh", None))
    kw.pop("exactType", kw.pop("et", None))
    if n is None and _is_sg(node) and not kw:
        rows = _sg_rows(node, attr, src, dst)
        if rows is not None:
            return _format(rows, plugs, pairs, typ) or None
    if n is None and attr and not kw:
        e = find_ext(node)
        if e is not None and ad.resolve(e.key, attr) is not None:      # an ai* attribute of a Maya node
            return _format(node_rows(names[0], src, dst), plugs, pairs, typ) or None
    if n is None:
        base = _BASE["listConnections"](*args, **kwargs)
        extra = _disp_rows(node, attr) if dst and not kw else []
        if extra:
            fmt = _format(extra, plugs, pairs, typ)
            have = list(base or [])
            base = have + (fmt if pairs else [x for x in fmt if x not in have])
        rows = node_rows(names[0], src, dst) if (_scene().get(CONNS) or find_ext(node)) else []
        if not rows:
            return base
        extra = _format(rows, plugs, pairs, typ)
        return (base or []) + extra or None
    if kw:
        raise TypeError(f"listConnections: Invalid flag '{next(iter(kw))}'")
    rows = node_rows(names[0], src, dst)
    return _format(rows, plugs, pairs, typ) or None


def sg_material(sg):
    """The material on shading group ``sg`` (a script's ``sets -renderable`` group too), or None."""
    from . import cmds_material_ops, cmds_uv_ops
    try:
        if cmds_uv_ops._groups().get(sg, None) == "":
            return None                       # an empty group nothing is connected to yet
        mat = cmds_uv_ops._material_of_group(sg)
    except Exception:
        mat = None
    if isinstance(mat, str):
        mat = bpy.data.materials.get(mat)
    if mat is None:
        try:
            mat = cmds_material_ops._sg_material(sg)
        except Exception:
            mat = None
    return mat if isinstance(mat, bpy.types.Material) else None


def _sg_disp_store():
    from . import cmds_shading_nodes as sn
    return sn._dict(_scene(), sn.SG_DISP_PROP)


def _disp_rows(node, attr):
    """A displacementShader's displacement -> <SG>.displacementShader (kept by cmds_shading_nodes)."""
    if attr not in ("", "displacement", "d"):
        return []
    try:
        store = _sg_disp_store()
    except Exception:
        return []
    return [(v, f"{sg}.displacementShader") for sg, v in store.items() if _split(v)[0] == node]


def _sg_rows(sg, attr, src, dst):
    """listConnections rows of a shading group holding an Arnold shader (or one the kit's lookup doesn't know):
    surfaceShader, displacementShader, dagSetMembers (source side); None to leave it to the kit."""
    mat = sg_material(sg)
    try:
        disp = _sg_disp_store().get(sg)
    except Exception:
        disp = None
    arnold = mat is not None and find(mat.name) is not None
    mine = [(dp, sp) for _s, sp, dp in conns() if _split(dp)[0] == sg]
    if not arnold and not mine:
        try:
            _BASE["listConnections"](sg)
            return None
        except (RuntimeError, ValueError):
            pass
    rows = []
    if src:
        try:
            members = _BASE["sets"](sg, q=True) or []
        except (RuntimeError, ValueError, TypeError):
            members = []
        for i, m in enumerate(members):
            m = str(m)
            if "." in m:
                continue
            ob = bpy.data.objects.get(m.rsplit("|", 1)[-1])
            shape = _shim.shape_of(ob) if ob is not None else m
            rows.append((f"{sg}.dagSetMembers[{i}]", f"{shape}.instObjGroups"))
        if mat is not None:
            rows.append((f"{sg}.surfaceShader", f"{mat.name}.outColor"))
        if disp:
            rows.append((f"{sg}.displacementShader", disp))
        rows += mine
    if attr:
        canon = {"ss": "surfaceShader", "ds": "displacementShader", "dsm": "dagSetMembers"}.get(attr, attr)
        rows = [r for r in rows if _matching(f"{sg}.{canon}", r[0])]
    return rows


def _type_ok(other, typ):
    if typ is None:
        return True
    nm = _split(other)[0]
    n = find(nm)
    if n is not None:
        return typ == n.type or typ in ad.spec(n.type)["inh"]
    t = _maya_type(nm)
    if t is None:
        return False
    if t == typ:
        return True
    from . import cmds_nodes
    try:
        return typ in cmds_nodes._chain(t)
    except Exception:
        return False


def _format(rows, plugs, pairs, typ):
    out = []
    for own, other in rows:
        if not _type_ok(other, typ):
            continue
        shown = other if plugs else _split(other)[0]
        out += [own, shown] if pairs else [shown]
    return out


def upstream(names):
    """Arnold-table sources upstream of ``names`` (any depth)."""
    seen, todo = set(), list(names)
    rows = conns()
    while todo:
        cur = todo.pop()
        for _s, sp, dp in rows:
            if _split(dp)[0] == cur:
                sn = _split(sp)[0]
                if sn not in seen and not sn.startswith("defaultColorMgtGlobals"):
                    seen.add(sn)
                    todo.append(sn)
    return seen


def _listHistory(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    base = None
    try:
        base = _BASE["listHistory"](*args, **kwargs)
    except (RuntimeError, ValueError, TypeError):
        if not any(find(n) or _is_sg(n) for n in names):
            raise
    if len(names) != 1 or set(kwargs) - {"pruneDagObjects", "pdo"} or not _scene().get(CONNS) and \
            find(names[0]) is None:
        return base
    start = [names[0]]
    if _is_sg(names[0]):
        mat = sg_material(names[0])
        if mat is not None:
            start.append(mat.name)
    found = upstream(start)
    out = list(base or [])
    for s in start:
        if s not in out:
            out.append(s)
    out += sorted(n for n in found if n not in out)
    return out or None


# --- sets / plug-in ------------------------------------------------------------------------------------------------------

def _light_transforms():
    out = []
    for n in _ordered(all_nodes()):
        if n.kind == 'shape' and ad.is_light(n.type) and n.meta(LIST):
            out.append(n.owner.name)
    return out


def _sets(*args, **kwargs):
    names = [str(a) for a in _flatten(args)]
    q = kwargs.get("query") or kwargs.get("q")
    fe = kwargs.get("forceElement", kwargs.get("fe"))
    if fe and (kwargs.get("edit") or kwargs.get("e")) and not q:
        mat = sg_material(str(fe))
        if mat is not None and find(mat.name) is not None:
            return _keep_selection(lambda: _BASE["sets"](*args, **kwargs))
    return _sets_rest(names, q, args, kwargs)


def _keep_selection(fn):
    """Run ``fn`` and put the selection back (Maya's sets -forceElement leaves it alone; the kit's face assignment
    goes through Edit Mode)."""
    from . import cmds_nodes
    sel = list(_shim._selection())
    extra = cmds_nodes.extra_selection()
    order = cmds_nodes._EXTRA.get("order")
    out = fn()
    if bpy.context.mode != 'OBJECT':
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except RuntimeError:
            pass
    _shim._select_only(sel)
    if extra:
        cmds_nodes.select_nodes(extra, keep_objects=True)
        if order:
            cmds_nodes._EXTRA["order"] = order
    return out


def _sets_rest(names, q, args, kwargs):
    if q and names == ["defaultLightSet"] and set(kwargs) <= {"query", "q"}:
        base = _BASE["sets"](*args, **kwargs) or []
        extra = [t for t in _light_transforms() if t not in base]
        return (list(base) + extra) or None
    return _BASE["sets"](*args, **kwargs)


def listSets(*args, **kwargs):
    """``listSets -object <node>`` (the kit's sets and shading groups holding it; an Arnold light's transform is in
    defaultLightSet), ``-type 1|2``."""
    f = _Flags("listSets", kwargs)
    obj = f.get("object", "o")
    typ = f.get("type", "t")
    f.get("allSets", "as", False)
    f.get("extendToShape", "ets", False)
    f.done()
    if obj is None:
        out = _shim.ls(type="objectSet") or []
        return out or None
    name = str(obj).rsplit("|", 1)[-1]
    out = []
    if name in _light_transforms() and typ in (None, 2):
        out.append("defaultLightSet")
    try:
        for s in _shim.ls(type="objectSet") or []:
            if s == "defaultLightSet" or s in out:
                continue
            members = _shim.sets(s, q=True) or []
            if name in [str(m).rsplit("|", 1)[-1] for m in members]:
                is_sg = _is_sg(s)
                if typ is None or (typ == 1 and is_sg) or (typ == 2 and not is_sg):
                    out.append(s)
    except (RuntimeError, ValueError, TypeError):
        pass
    if name not in _light_transforms():
        ob = bpy.data.objects.get(name)
        if ob is not None and ob.type == 'LIGHT' and typ in (None, 2) and "defaultLightSet" not in out:
            out.insert(0, "defaultLightSet")
    return out or None


def _loadPlugin(*args, **kwargs):
    out = _BASE["loadPlugin"](*args, **kwargs)
    for n in _flatten(args):
        if str(n).rsplit("/", 1)[-1].split(".")[0] == PLUGIN:
            set_loaded(True)
    return out


def pluginInfo(*args, **kwargs):
    """``pluginInfo mtoa -q -loaded / -version / -dependNode / -command`` (the kit's Arnold layer)."""
    f = _Flags("pluginInfo", kwargs)
    f.get("query", "q", False)
    is_loaded = f.get("loaded", "l", False)
    ver = f.get("version", "v", False)
    deps = f.get("dependNode", "dn", False)
    cmds_ = f.get("command", "c", False)
    f.get("registered", "r", False)
    f.get("name", "n", False)
    f.get("path", "p", False)
    f.get("vendor", "vd", False)
    f.get("autoload", "a", None)
    f.done()
    names = [str(a) for a in _flatten(args)]
    name = names[0].split(".")[0] if names else ""
    if name != PLUGIN:
        return False if is_loaded else None
    if is_loaded:
        return loaded()
    if ver:
        return ad.version()
    if deps:
        return sorted(ad.types())
    if cmds_:
        return ["arnoldFlushCache"]
    return True


def arnoldFlushCache(*args, **kwargs):
    """Arnold > Utilities > Flush Caches (textures / skydome / quads / selected textures / all): Blender keeps no
    Arnold caches, nothing changes."""
    f = _Flags("arnoldFlushCache", kwargs)
    for flag, short in (("textures", "t"), ("skydome", "s"), ("quads", "q"), ("flushall", "fa"),
                        ("selected_textures", "st"), ("lights", "l")):
        f.get(flag, short, False)
    f.done()
    return None


def _select(*args, **kwargs):
    names = [str(a).rsplit("|", 1)[-1] for a in _flatten(args)]
    if names and set(kwargs) <= {"replace", "r"}:
        nodes = [find(n) for n in names]
        if all(n is not None and n.kind != 'shape' for n in nodes):
            from . import cmds_nodes
            cmds_nodes.select_nodes(names)
            return None
    return _BASE["select"](*args, **kwargs)



_KIND_OF_LIST = {"defaultShaderList1": "shader", "defaultTextureList1": "texture",
                 "defaultRenderUtilityList1": "utility"}


def _clone(n):
    """A copy of Arnold node ``n`` (values, default list; no connections), named like Maya's duplicate."""
    from ..operators import naming
    lst = n.meta(LIST)
    how = _KIND_OF_LIST.get(lst.split(".")[0]) if isinstance(lst, str) else None
    base = naming.base_name(n.name)
    new = create(n.type, _next_name(base), how, select=False)
    st = new.store(create=True)
    for k, v in n.store().items():
        st[k] = _plain(v)
    _sync(new)
    return new


def _duplicate(*args, **kwargs):
    """``duplicate`` of Arnold shaders / textures / utilities (``-upstreamNodes``: the network above them too, its
    connections copied); the copies are selected. Anything else is the kit's."""
    names = [str(a) for a in _flatten(args)]
    nodes = [find(n) for n in names]
    if not names or not all(n is not None and n.kind != 'shape' for n in nodes):
        return _BASE["duplicate"](*args, **kwargs)
    f = _Flags("duplicate", kwargs)
    up = f.get("upstreamNodes", "un", False)
    f.get("returnRootsOnly", "rr", False)
    name = f.get("name", "n")
    f.done()
    copies, out = {}, []
    for n in nodes:
        c = _clone(n)
        if name and len(nodes) == 1:
            c = find(_rename(c.name, name)) or c
        copies[n.name] = c.name
        out.append(c.name)
    if up:
        todo = [n.name for n in nodes]
        while todo:
            cur = todo.pop(0)
            for _s, sp, dp in conns():
                sn = _split(sp)[0]
                if _split(dp)[0] == cur and sn not in copies and find(sn) is not None:
                    c = _clone(find(sn))
                    copies[sn] = c.name
                    out.append(c.name)
                    todo.append(sn)
        for _s, sp, dp in conns():
            sn, sa = _split(sp)
            dn, da = _split(dp)
            if dn in copies and sn in copies:
                _connect_raw(f"{copies[sn]}.{sa}", f"{copies[dn]}.{da}")
        for c in out:
            _sync_name(c)
    return out                       # Maya's duplicate of shading nodes leaves the selection alone
