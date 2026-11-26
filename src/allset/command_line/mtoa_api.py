# SPDX-License-Identifier: GPL-3.0-or-later
"""The parts of MtoA's Python package (``mtoa``) that artists' scripts and the Arnold menu call, on the kit's Arnold
layer (cmds_arnold_ops.py); the parity harness and the kit's script editor import them as ``mtoa.core``,
``mtoa.utils`` and ``mtoa.aovs`` (``install_modules``).

- ``core.createOptions()``: the render-settings nodes defaultArnoldRenderOptions / defaultArnoldDriver /
  defaultArnoldDisplayDriver / defaultArnoldFilter / defaultArnoldDenoiser with MtoA's values and connections
  (made once).
- ``utils.createLocator(type, asLight=False)``: Arnold > Lights > Area / Skydome / Photometric / Light Portal ...:
  transform ``<type>N`` with shape ``<type>ShapeN``, selected; returns ("|<transform>|<shape>", "<transform>").
- ``utils.createMeshLight()``: Arnold > Lights > Mesh Light on the selected mesh: ``light_<mesh>`` under the mesh's
  transform, its inMesh fed by the mesh, showOriginalMesh driving the mesh's visibility (off).
- ``aovs.AOVInterface()``: ``addAOV(name, aovType=None)`` (``aiAOV_<name>``, Arnold's built-in AOV type, the
  default driver and filter, Z / N / P / ID / motionvector get their own closest filter, ``aovList[next]``),
  ``getAOVs()`` (sorted by name), ``removeAOV(name)`` (the node goes, its aovList element stays like Maya's)."""

import types

import bpy

from . import arnold_data as ad
from . import cmds_arnold_ops as ops

# Arnold's built-in AOV types (aiAOV.type enum: int 1, uint 2, bool 3, float 4, rgb 5, rgba 6, vector 7, vector2 9)
_AOV_TYPES = {"RGBA": 6, "beauty": 6, "shadow_matte": 6, "N": 7, "P": 7, "Pref": 7, "Z": 4, "volume_Z": 4,
              "cputime": 4, "raycount": 4, "AA_inv_density": 4, "ID": 2, "motionvector": 5}
_TYPE_NAMES = {"int": 1, "uint": 2, "bool": 3, "float": 4, "rgb": 5, "rgba": 6, "vector": 7, "vector2": 9,
               "pointer": 11}
_CLOSEST = ("Z", "N", "P", "Pref", "ID", "volume_Z", "motionvector")
OPTIONS = "defaultArnoldRenderOptions"


def _cmds():
    from . import cmds_shim
    return cmds_shim


# --- mtoa.core ---------------------------------------------------------------------------------------------------------

def createOptions(*_args, **_kwargs):
    """The Arnold render-settings nodes, made once with MtoA's values and connections."""
    g, order = ad.globals_spec()
    made = []
    for name in order or sorted(g):
        if ops.find(name) is None and name in g:
            node = ops.create(g[name]["type"], name, None, select=False)
            if node.name != name:
                from . import cmds_r11b_ops
                nodes = cmds_r11b_ops._nodes()
                nodes[name] = ops._plain(nodes[node.name])
                del nodes[node.name]
            made.append(name)
    if OPTIONS in made:
        for attr, src in g[OPTIONS]["in"]:
            if ops._source_of(f"{OPTIONS}.{attr}") is None:
                ops._connect_raw(src, f"{OPTIONS}.{attr}")
    for name in made:
        n = ops.find(name)
        if n is not None:
            ops._sync(n)
    return None


# --- mtoa.utils --------------------------------------------------------------------------------------------------------

def createLocator(locatorType, asLight=False):
    """A transform ``<type>N`` with an Arnold shape ``<type>ShapeN`` (Maya's numbering, one past both names)."""
    from ..operators import naming
    t = str(locatorType)
    if not ad.is_type(t):
        raise RuntimeError(f"createLocator: unknown Arnold type {t}")
    taken = ops._taken()
    n = naming.next_number(t, taken, taken, t + "Shape")
    tname, sname = f"{t}{n}", f"{t}Shape{n}"
    node = ops.create(t, None, "locator" if asLight else None, select=False, transform=tname, shape=sname)
    ob = node.owner
    _cmds()._select_only([ob])
    from . import cmds_nodes
    cmds_nodes.select_nodes([ob.name])
    return (f"|{ob.name}|{node.name}", ob.name)


def createMeshLight(legacy=False, centerPivot=True):
    """Arnold > Lights > Mesh Light: an aiMeshLight under each selected mesh's transform."""
    cmds = _cmds()
    sel = [o for o in cmds._selection() if o.type == 'MESH']
    if not sel:
        raise RuntimeError("createMeshLight: select a mesh")
    last = None
    for mesh in sel:
        shape = cmds.shape_of(mesh)
        tname = ops._unique(f"light_{mesh.name}")
        node = ops.create("aiMeshLight", None, "locator", select=False, transform=tname, shape=f"{tname}Shape",
                          parent=mesh)
        ops._connect_raw(f"{shape}.outMesh", f"{node.name}.inMesh")
        try:
            cmds.setAttr(f"{shape}.visibility", False)
        except (RuntimeError, ValueError, TypeError):
            pass
        ops._connect_raw(f"{node.name}.showOriginalMesh", f"{shape}.visibility")
        last = node.owner
    if last is not None:
        cmds._select_only([last])
        from . import cmds_nodes
        cmds_nodes.select_nodes([last.name])
    return None


# --- mtoa.aovs ---------------------------------------------------------------------------------------------------------

class SceneAOV:
    """An AOV of the scene: ``name`` (the AOV), ``node`` (its aiAOV node), ``index`` (its aovList element)."""

    def __init__(self, node, index):
        self.node = node
        self.index = index

    @property
    def name(self):
        return _cmds().getAttr(self.node + ".name")

    def __repr__(self):
        return f"SceneAOV({self.node!r}, {self.index})"

    def __eq__(self, other):
        return isinstance(other, SceneAOV) and other.node == self.node

    def __hash__(self):
        return hash(self.node)


class AOVInterface:
    """Arnold > AOVs (Render Settings > AOVs tab): the AOVs on defaultArnoldRenderOptions.aovList."""

    def __init__(self, node=None):
        self.node = node or OPTIONS
        if ops.find(self.node) is None:
            createOptions()

    def _rows(self):
        out = []
        for _s, src, dst in ops.conns():
            dn, da = ops._split(dst)
            if dn == self.node and da.startswith("aovList["):
                sn = ops._split(src)[0]
                if ops.find(sn) is not None:
                    out.append(SceneAOV(sn, int(da[len("aovList["):-1])))
        return out

    def getAOVs(self, enabled=None, sort=True, include_globals=False):
        rows = self._rows()
        if enabled is not None:
            rows = [r for r in rows if bool(_cmds().getAttr(r.node + ".enabled")) == bool(enabled)]
        return sorted(rows, key=lambda r: r.name) if sort else rows

    def getAOVNode(self, aovName):
        for r in self._rows():
            if r.name == aovName:
                return r.node
        return None

    def addAOV(self, aovName, aovType=None, aovShader=None):
        cmds = _cmds()
        name = str(aovName)
        if self.getAOVNode(name) is not None:
            return next(r for r in self._rows() if r.name == name)
        node = ops.create("aiAOV", f"aiAOV_{name}", None, select=False)
        cmds.setAttr(node.name + ".name", name, type="string")
        if aovType is None:
            t = _AOV_TYPES.get(name, 5)
        else:
            t = _TYPE_NAMES.get(str(aovType), aovType) if not isinstance(aovType, int) else aovType
        cmds.setAttr(node.name + ".type", int(t))
        ops._connect_raw("defaultArnoldDriver.message", f"{node.name}.outputs[0].driver")
        if name in _CLOSEST:
            filt = ops.create("aiAOVFilter", None, None, select=False)
            cmds.setAttr(filt.name + ".aiTranslator", "closest", type="string")
            ops._connect_raw(f"{filt.name}.message", f"{node.name}.outputs[0].filter")
        else:
            ops._connect_raw("defaultArnoldFilter.message", f"{node.name}.outputs[0].filter")
        rf = ops.ref(ops.find(self.node), "aovList")
        index = ops._next_index(self.node, rf)
        kept = ops.find(self.node).meta(ops.KEPT, []) or []
        while f"aovList[{index}]" in kept:
            index += 1
        ops._connect_raw(f"{node.name}.message", f"{self.node}.aovList[{index}]")
        ops._sync(ops.find(self.node))
        return SceneAOV(node.name, index)

    def removeAOV(self, aov):
        node = aov.node if isinstance(aov, SceneAOV) else self.getAOVNode(str(aov))
        if node is None:
            return False
        _cmds().delete(node)
        ops._sync(ops.find(self.node))
        return True

    def removeAOVs(self, names):
        for n in names:
            self.removeAOV(n)


# --- module install ------------------------------------------------------------------------------------------------------

def modules():
    """{"mtoa": package, "mtoa.core": ..., "mtoa.utils": ..., "mtoa.aovs": ...} module objects."""
    pkg = types.ModuleType("mtoa")
    pkg.__path__ = []
    core = types.ModuleType("mtoa.core")
    core.createOptions = createOptions
    utils = types.ModuleType("mtoa.utils")
    utils.createLocator = createLocator
    utils.createMeshLight = createMeshLight
    aovs = types.ModuleType("mtoa.aovs")
    aovs.AOVInterface = AOVInterface
    aovs.SceneAOV = SceneAOV
    pkg.core, pkg.utils, pkg.aovs = core, utils, aovs
    return {"mtoa": pkg, "mtoa.core": core, "mtoa.utils": utils, "mtoa.aovs": aovs}


def install_modules(target):
    """Put the ``mtoa`` modules in ``target`` (the caller's module table, e.g. the parity harness's)."""
    for name, mod in modules().items():
        target[name] = mod
    return target


del bpy
