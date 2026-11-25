# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 15 (parity scenarios 2400-2568; values from Maya 2027.3):

- Toon > Assign Fill Shader (AssignToonShaderSolid ... CircleHighlight): Maya's toon fill materials, a
  surfaceShader ``solidShader`` or a rampShader ``lightAngleShader`` / ``shadedBrightnessShader`` / ... with Maya's
  ramp colours, diffuse and specularity, in a new ``<type>NSG`` shading group, assigned to the selected objects;
  Toon > Reverse Surfaces (ReverseToonObjects): ``polyNormal -normalMode 0`` on the selected meshes, the object and
  its faces selected after, as Maya does.
- Select > Convert Selection > To Face Path (SelectFacePath): the edge ring of each selected edge, then the faces
  on those edges; Select > Cluster Curve (ClusterCurve): one cluster per CV of the selected curves; Select / Edit >
  (Delete) All by Type > Strokes (the kit has no Paint Effects strokes: nothing is selected / nothing goes).
- Fluids > 3D Container / 2D Container (Create3DContainer / Create2DContainer) with Maya's default options:
  10 x 10 x 10 voxels in 10 units, 40 x 40 x 1 voxels in 10 x 10 x 0.25 units.
- nCloth > Remove nCloth (nClothRemove): the selected meshes' nCloth goes, the mesh keeps its input shape name;
  Fields/Solvers > Set Rigid Body Collision (SetRigidBodyCollision): the selected rigid bodies collide again (the
  helper constraints Set Rigid Body Interpenetration made go).
- Toon > Set Camera Background Color > persp / front / side / top: ``setAttr / getAttr <camera>Shape.backgroundColor``
  of the startup cameras (kept on the scene: the kit draws those cameras as Outliner rows only).
- Hypershade > Create > Materials > Hair Physical Shader (a data node like batch 14's; ``listRelatives`` of a data
  node: None); ``getAttr`` of a fluid container's resolution / dimensions.
- Modify > Asset > Advanced Assets > Publish as Selection Transform / Publish Parent Anchor / Publish Child Anchor
  and their Unpublish items, Publish Connections (the members' plugs driven from outside the asset are published
  under their attribute names); ``container -q -publishAsRoot / -publishAsParent / -publishAsChild``.
- Visualize > Time Slider Bookmarks > Delete All Bookmarks (DeleteAllBookmarks).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["container", "shadingNode", "getAttr", "setAttr", "listRelatives"]
_TOON_RUNTIME = ["AssignToonShaderSolid", "AssignToonShaderLightAngle", "AssignToonShaderShadedBrightness",
                 "AssignToonShaderThreeToneBrightness", "AssignToonShaderDarkProfile", "AssignToonShaderRimLight",
                 "AssignToonShaderCircleHighlight"]
_RUNTIME = _TOON_RUNTIME + ["ReverseToonObjects", "SelectFacePath", "ClusterCurve", "SelectAllStrokes",
                            "DeleteAllStrokes", "Create3DContainer", "Create2DContainer", "nClothRemove",
                            "SetRigidBodyCollision", "PublishRootTransform", "PublishParentAnchor",
                            "PublishChildAnchor", "UnpublishParentAnchor", "UnpublishChildAnchor",
                            "PublishConnections", "DeleteAllBookmarks"]
__all__ = _WRAPPED + _RUNTIME
MEL_PROCS = ("nClothRemove",)      # lower-case runtime commands mel.eval runs by name

_BASE = {}
CAMERA_BG_PROP = "allset_cov15_camera_bg"   # scene: {startup camera shape: [r, g, b]} (Toon > Set Camera Background Color)
_CAMERA_BG_DEFAULT = (0.0, 0.0, 0.0)
# Maya's assignToonShader materials: (type, name, {attribute: value}) as Maya 2027 makes them; a rampShader's outColor
# is the value Maya's getAttr gives without a render (parity 2458-2462)
_RAMP = {"color[0].color_Interp": 0, "color[1].color_Position": 0.5, "color[1].color_Color": (1.0, 1.0, 1.0),
         "specularity": 0.0}
TOON = {
    "AssignToonShaderSolid": ("surfaceShader", "solidShader", {"outColor": (1.0, 1.0, 1.0)}),
    "AssignToonShaderLightAngle": ("rampShader", "lightAngleShader", dict(_RAMP, diffuse=0.0)),
    "AssignToonShaderShadedBrightness": ("rampShader", "shadedBrightnessShader", dict(
        _RAMP, diffuse=1.0, outColor=(0.5, 0.5, 0.5))),
    "AssignToonShaderThreeToneBrightness": ("rampShader", "threeToneBrightnessShader", dict(
        _RAMP, diffuse=1.0, eccentricity=0.5, **{
            "color[0].color_Color": (0.63, 0.0736653, 0.02331), "color[1].color_Color": (1.0, 0.341086, 0.311),
            "color[2].color_Position": 0.77, "color[2].color_Color": (1.0, 0.817299, 0.684),
            "color[2].color_Interp": 1, "outColor": (0.63, 0.0736653, 0.02331)})),
    "AssignToonShaderDarkProfile": ("rampShader", "darkProfileShader", dict(
        _RAMP, diffuse=0.5, outColor=(0.2, 0.2, 0.2), **{"color[0].color_Color": (0.8, 0.8, 0.8)})),
    "AssignToonShaderRimLight": ("rampShader", "rimLightShader", dict(
        _RAMP, diffuse=0.5, outColor=(1.2, 1.2, 1.2),
        **{"color[0].color_Color": (0.2, 0.2, 0.2), "color[1].color_Color": (0.6, 0.6, 0.6)})),
    "AssignToonShaderCircleHighlight": ("rampShader", "circleHighlightShader", dict(
        _RAMP, diffuse=0.5, eccentricity=0.5, specularity=1.0, **{
            "color[0].color_Color": (0.6, 0.3, 0.3), "color[1].color_Position": 0.6,
            "color[1].color_Color": (0.9, 0.4, 0.3), "outColor": (0.6, 0.3, 0.3)})),
}
DATA_SHADERS = ("hairPhysicalShader",)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _r11b():
    from . import cmds_r11b_ops
    return cmds_r11b_ops


def _cov14():
    from . import cmds_cov14_ops
    return cmds_cov14_ops


def _sel_names():
    return [str(n) for n in (_shim.ls(selection=True) or [])]


# --- Toon -------------------------------------------------------------------------------------------------------------

def _next_group(typ):
    taken = set(_shim.ls(type="shadingEngine") or [])
    i = 1
    while f"{typ}{i}SG" in taken:
        i += 1
    return f"{typ}{i}SG"


def _assign_toon(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        sel = _sel_names()
        typ, name, attrs = TOON[cmd]
        mat = _shim.shadingNode(typ, asShader=True, name=name)
        sg = _shim.sets(renderable=True, noSurfaceShader=True, empty=True, name=_next_group(typ))
        _shim.connectAttr(mat + ".outColor", sg + ".surfaceShader")
        for attr, value in attrs.items():
            if isinstance(value, tuple):
                _shim.setAttr(f"{mat}.{attr}", *value, type="double3")
            else:
                _shim.setAttr(f"{mat}.{attr}", value)
        if sel:
            _shim.sets(sel, edit=True, forceElement=sg)
            _shim.select(sel)
        return None
    fn.__doc__ = f"Toon > Assign Fill Shader ({cmd}): Maya's {TOON[cmd][1]} on the selected objects."
    return fn


for _cmd in _TOON_RUNTIME:
    globals()[_cmd] = _assign_toon(_cmd)
del _cmd


def ReverseToonObjects(*args, **kwargs):
    """Toon > Reverse Surfaces: the selected meshes' normals reversed (polyNormal -normalMode 0); the object and
    its faces stay selected, as Maya's reverseToonObjects leaves them."""
    _runtime("ReverseToonObjects", args, kwargs)
    meshes = [o.name for o in _shim._selection() if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("ReverseToonObjects: select polygon objects")
    keep = []
    for name in meshes:
        _shim.polyNormal(name, normalMode=0, userNormalMode=0, constructionHistory=True)
        keep += [name, name + ".f[*]"]
    _shim.select(keep)
    return None


# --- Select -----------------------------------------------------------------------------------------------------------

def SelectFacePath(*args, **kwargs):
    """Select > Convert Selection > To Face Path: the edge ring of each selected edge, then the faces on them."""
    _runtime("SelectFacePath", args, kwargs)
    import bmesh
    edges = [n for n in (_shim.ls(selection=True, flatten=True) or []) if ".e[" in str(n)]
    out = []
    for e in edges:
        obj, idx = str(e).split(".e[", 1)
        ring = _shim.polySelect(obj, edgeRing=int(idx.rstrip("]")), noSelection=True) or []
        ob = _shim._object(obj)
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.edges.ensure_lookup_table()
        faces = sorted({f.index for i in set(ring) for f in bm.edges[int(i)].link_faces})
        bm.free()
        out += [f"{obj}.f[{i}]" for i in faces if f"{obj}.f[{i}]" not in out]
    if out:
        _shim.select(out)
    else:
        _shim.select(clear=True)
    return None


def ClusterCurve(*args, **kwargs):
    """Select > Cluster Curve: a cluster on each CV of the selected curves (cluster1 ... in CV order); the last
    handle is selected."""
    _runtime("ClusterCurve", args, kwargs)
    curves = [o.name for o in _shim._selection() if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("ClusterCurve: select curves")
    for name in curves:
        for cv in _shim.ls(name + ".cv[*]", flatten=True) or []:
            _shim.cluster(cv)
    return None


def SelectAllStrokes(*args, **kwargs):
    """Select > All by Type > Strokes: the kit has no Paint Effects strokes, so the selection is cleared."""
    _runtime("SelectAllStrokes", args, kwargs)
    _shim.select(clear=True)
    return None


def DeleteAllStrokes(*args, **kwargs):
    """Edit > Delete All by Type > Strokes: the kit has no Paint Effects strokes, nothing goes."""
    _runtime("DeleteAllStrokes", args, kwargs)
    return None


# --- Fluids, nCloth, rigid bodies ---------------------------------------------------------------------------------------

def Create3DContainer(*args, **kwargs):
    """Fluids > 3D Container (default options): 10 x 10 x 10 voxels, 10 units."""
    _runtime("Create3DContainer", args, kwargs)
    _r11b().create3DFluid(10, 10, 10, 10, 10, 10)
    return None


def Create2DContainer(*args, **kwargs):
    """Fluids > 2D Container (default options): 40 x 40 x 1 voxels, 10 x 10 x 0.25 units."""
    _runtime("Create2DContainer", args, kwargs)
    _r11b().create3DFluid(40, 40, 1, 10, 10, 0.25)
    return None


def nClothRemove(*args, **kwargs):
    """nCloth > Remove nCloth: the nCloth of each selected mesh (or selected nCloth) goes; the mesh gets its input
    shape name back; the nucleus stays."""
    _runtime("nClothRemove", args, kwargs)
    from . import cmds_dyn_ops as dyn_ops
    from ..operators import maya_dynamics as dyn
    sel = {o.name for o in _shim._selection()}
    cloths = [o for o in bpy.context.scene.objects if dyn_ops._shape_kind(o) == "nCloth"
              and (o.name in sel or str(o.get(dyn.DYN_INPUT, "")) in sel)]
    if not cloths:
        raise RuntimeError("nClothRemove: select nCloth objects")
    for ob in cloths:
        dyn_ops._drop_dyn_transform(ob)
    _shim._view_layer()
    return None


def SetRigidBodyCollision(*args, **kwargs):
    """Fields/Solvers > Set Rigid Body Collision: the selected rigid bodies collide with each other again."""
    _runtime("SetRigidBodyCollision", args, kwargs)
    from ..operators import maya_dynamics as dyn
    sel = set(_shim._selection())
    for ob in [o for o in bpy.data.objects if o.get(dyn.HELPER) and o.rigid_body_constraint is not None]:
        rbc = ob.rigid_body_constraint
        if rbc.disable_collisions and rbc.object1 in sel and rbc.object2 in sel:
            bpy.data.objects.remove(ob)
    _shim._view_layer()
    _shim._select_only([o for o in sel if o.name in bpy.data.objects])
    return None


# --- Hypershade ---------------------------------------------------------------------------------------------------------

def shadingNode(*args, **kwargs):
    """``shadingNode``; also Hypershade > Create > Hair Physical Shader (a data node)."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in DATA_SHADERS:
        f = _Flags("shadingNode", kwargs)
        name = f.get("name", "n")
        for long, short in (("asShader", "asShader"), ("asUtility", "au"), ("asTexture", "at"),
                            ("skipSelect", "ss"), ("shared", "s")):
            f.get(long, short, False)
        f.done()
        return _cov14()._shading_data_node(types[0], name)
    return _BASE["shadingNode"](*args, **kwargs)


def _data_node(name):
    return _r11b()._node(str(name).rsplit("|", 1)[-1]) is not None and bpy.data.objects.get(str(name)) is None


def listRelatives(*args, **kwargs):
    """``listRelatives``; a data node (Hair Physical Shader, batch-14 shading nodes) has no relatives: None."""
    names = [str(n) for n in _flatten(args)]
    if names and all(_data_node(n) for n in names):
        return None
    return _BASE["listRelatives"](*args, **kwargs)


def _startup_camera_bg(plug):
    """The startup camera shape (perspShape, topShape, frontShape, sideShape) of a backgroundColor plug, or None:
    the kit draws those cameras as Outliner rows only, so their background colour is kept on the scene."""
    node, _dot, attr = str(plug).rpartition(".")
    node = node.rsplit("|", 1)[-1]
    shapes = {c + "Shape" for c in _shim.DEFAULT_CAMERAS}
    if node in _shim.DEFAULT_CAMERAS:
        node += "Shape"
    if node in shapes and attr in ("backgroundColor", "bgc") and bpy.data.objects.get(node) is None:
        return node
    return None


def _camera_bg():
    rec = bpy.context.scene.get(CAMERA_BG_PROP)
    return rec.to_dict() if hasattr(rec, "to_dict") else dict(rec or {})


def setAttr(*args, **kwargs):
    """``setAttr``; also the startup cameras' backgroundColor (Toon > Set Camera Background Color)."""
    flat = list(_flatten(args))
    if flat and _startup_camera_bg(flat[0]) is not None:
        f = _Flags("setAttr", kwargs)
        typ = f.get("type", "typ")
        f.done()
        vals = [float(v) for v in flat[1:]]
        if len(vals) != 3 or typ not in (None, "double3", "float3"):
            raise RuntimeError("setAttr: backgroundColor takes three values (-type double3)")
        rec = _camera_bg()
        rec[_startup_camera_bg(flat[0])] = vals
        bpy.context.scene[CAMERA_BG_PROP] = rec
        return None
    return _BASE["setAttr"](*args, **kwargs)


def getAttr(*args, **kwargs):
    """``getAttr``; also a fluid container's ``resolution`` / ``dimensions`` (Fluids > 3D / 2D Container) and the
    startup cameras' backgroundColor."""
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and not kwargs and _startup_camera_bg(names[0]) is not None:
        return [tuple(float(v) for v in _camera_bg().get(_startup_camera_bg(names[0]), _CAMERA_BG_DEFAULT))]
    if len(names) == 1 and not kwargs and "." in names[0]:
        node, attr = names[0].split(".", 1)
        if attr in ("resolution", "dimensions"):
            r11b = _r11b()
            try:
                ob = _shim._object(node)
            except (ValueError, RuntimeError):
                ob = None
            rec = ob.get(r11b.FLUID_PROP) if ob is not None else None
            if rec is not None:
                vals = list(rec[attr])
                return [tuple(int(v) for v in vals) if attr == "resolution" else tuple(float(v) for v in vals)]
    return _BASE["getAttr"](*args, **kwargs)


# --- assets ---------------------------------------------------------------------------------------------------------------

def _asset_of(node):
    for name in sorted(_cov14()._containers()):
        if node in _cov14()._members(name):
            return name
    return None


def _publish_rec(name):
    rec = _r11b()._node(name)
    return rec


def _set_publish(name, key, value):
    nodes = _r11b()._nodes()
    rec = nodes[name]
    rec[key] = value
    nodes[name] = rec


def _selected_members(cmd):
    out = []
    for n in _sel_names():
        asset = _asset_of(n)
        if asset is not None:
            out.append((asset, n))
    if not out:
        raise RuntimeError(f"{cmd}: select nodes in an asset")
    return out


def PublishRootTransform(*args, **kwargs):
    """Modify > Asset > Advanced Assets > Publish as Selection Transform: the selected member becomes the asset's
    selection transform, published as its rootParent and rootChild anchors too."""
    _runtime("PublishRootTransform", args, kwargs)
    for asset, node in _selected_members("PublishRootTransform"):
        rec = _publish_rec(asset)
        _set_publish(asset, "root", node)
        _set_publish(asset, "parents", [p for p in rec.get("parents", ()) if p[0] != "rootParent"] + [["rootParent", node]])
        rec = _publish_rec(asset)
        _set_publish(asset, "children", [p for p in rec.get("children", ()) if p[0] != "rootChild"] + [["rootChild", node]])
    return None


def _anchor(cmd, key, label, publish):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        for asset, node in _selected_members(cmd):
            pairs = [list(p) for p in _publish_rec(asset).get(key, ())]
            if publish:
                pairs = [p for p in pairs if p[1] != node] + [[label, node]]
            else:
                pairs = [p for p in pairs if p[1] != node]
            _set_publish(asset, key, pairs)
        return None
    what = "Parent" if key == "parents" else "Child"
    fn.__doc__ = (f"Modify > Asset > Advanced Assets > {'Publish' if publish else 'Unpublish'} {what} Anchor: the "
                  f"selected member {'published as' if publish else 'no longer'} the asset's {label} anchor.")
    return fn


PublishParentAnchor = _anchor("PublishParentAnchor", "parents", "parent", True)
PublishChildAnchor = _anchor("PublishChildAnchor", "children", "child", True)
UnpublishParentAnchor = _anchor("UnpublishParentAnchor", "parents", "parent", False)
UnpublishChildAnchor = _anchor("UnpublishChildAnchor", "children", "child", False)


def PublishConnections(*args, **kwargs):
    """Modify > Asset > Publish Connections: each plug of the selected assets' members that a node outside the asset
    drives is published (and bound) under its attribute's long name."""
    _runtime("PublishConnections", args, kwargs)
    assets = [n for n in _sel_names() if n in _cov14()._containers()]
    if not assets:
        raise RuntimeError("PublishConnections: No containers selected.")
    for asset in assets:
        members = set(_cov14()._members(asset))
        for m in sorted(members):
            if bpy.data.objects.get(m) is None:
                continue
            for attr in _shim.listAttr(m, keyable=True) or []:
                src = _shim.listConnections(f"{m}.{attr}", source=True, destination=False, plugs=True) or []
                if src and str(src[0]).split(".", 1)[0] not in members:
                    _shim.container(asset, edit=True, publishAndBind=[f"{m}.{attr}", attr])
    return None


def container(*args, **kwargs):
    """``container``; also -q -publishAsRoot / -publishAsParent / -publishAsChild (the anchors published by the
    Modify > Asset > Advanced Assets items)."""
    kw = dict(kwargs)
    if kw.get("query") or kw.get("q"):
        names = [str(a) for a in _flatten(args)]
        for long, short, key in (("publishAsRoot", "par", "root"), ("publishAsParent", "pap", "parents"),
                                 ("publishAsChild", "pac", "children")):
            if (long in kw or short in kw) and len(names) == 1 and names[0] in _cov14()._containers():
                kw.pop(long, None)
                kw.pop(short, None)
                kw.pop("query", None)
                kw.pop("q", None)
                _Flags("container", kw).done()
                value = _publish_rec(names[0]).get(key)
                if key == "root":
                    return value or None
                return [x for p in (value or ()) for x in p] or None
    return _BASE["container"](*args, **kwargs)


# --- bookmarks --------------------------------------------------------------------------------------------------------------

def DeleteAllBookmarks(*args, **kwargs):
    """Visualize > Time Slider Bookmarks > Delete All Bookmarks."""
    _runtime("DeleteAllBookmarks", args, kwargs)
    from . import cmds_cov13_ops
    names = [b[0] for b in cmds_cov13_ops.bookmarks()]
    if names:
        _shim.delete(names)
    return None
