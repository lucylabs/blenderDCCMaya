"""Stand-ins for maya.cmds commands the kit's cmds shim does not have, built on the kit's own menu operators
(what an artist gets from the menu item). They let the harness compare the kit's geometry even where the shim has no
command; every use is recorded in the JSON (``adapted``) and in the report, and ``run_blender.py --no-adapters``
turns them off (the scenario is then "unsupported: <command>").

They live here, not in the extension: the extension code is not edited by the harness.
"""

import re
from importlib import import_module

import bpy

MODULE = "bl_ext.user_default.allset"


def _shim():
    return import_module(MODULE + ".command_line.cmds_shim")


def _flatten(args):
    for a in args:
        if isinstance(a, (list, tuple)):
            yield from _flatten(a)
        else:
            yield a


def _flags(kw, *names, default=None):
    for n in names:
        if n in kw:
            return kw.pop(n)
    return default


def _activate(obs):
    vl = bpy.context.view_layer
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for o in vl.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    vl.objects.active = obs[-1]


# The first stand-ins (polyCone, polyTorus, polyBevel3 / polyBevel, polySmooth, polyUnite, polyAutoProjection,
# polyPlanarProjection, polyPrism / Pyramid / Pipe / Helix / Platonic, matchTransform, instance, ungroup, polyCBoolOp)
# are real shim commands now (kit command_line/cmds_shim.py, cmds_poly_ops.py, cmds_dag_ops.py), and so are the
# component / UV menu items (polyExtrudeEdge ... polySoftEdge, polyMapCut ... u3dLayout: cmds_poly_ops2.py,
# cmds_uv_ops.py) and skinCluster / ikHandle (cmds_deform_ops.py).
ADAPTERS = {}


# --- menu-item stand-ins (scenarios 30+) ------------------------------------------------------------------------------
# Each runs the operator the kit's Maya menu item runs (ui/menu_map.MAP[path]) on the named components (edit mode) or
# objects (object mode). Maya flags are mapped to operator properties; flags at Maya's value that need no mapping are
# ignored; any other flag makes the scenario "unsupported: <cmd>: Invalid flag '<flag>'".

def _menu_op(path):
    if path.startswith("op:"):              # an operator the menu table doesn't list (UV Editor items)
        return path[3:], {}
    item = import_module(MODULE + ".ui.menu_map").MAP[path]
    if isinstance(item, str):
        return item, {}
    if item[0] == "v3d":
        return item[1], dict(item[2])
    if item[0] in ("tool", "menu", "prop"):
        raise RuntimeError("adapter: %s is a %s item" % (path, item[0]))
    return item[0], dict(item[1])


def _call(opid, props):
    mod, name = opid.split(".")
    r = getattr(getattr(bpy.ops, mod), name)(**props)
    if r != {'FINISHED'}:
        raise RuntimeError("%s: %s" % (opid, r))


def _map_flags(cmd, kw, flagmap, ignore=()):
    """{prop: value} from Maya flags. flagmap: {(long, short): prop or (prop, convert)}; ignore: flag names."""
    props = {}
    for flags, prop in flagmap.items():
        v = _flags(kw, *flags)
        if v is None:
            continue
        if isinstance(prop, tuple):
            prop, conv = prop
            v = conv(v)
        props[prop] = v
    for f in list(kw):
        if f in ignore:
            kw.pop(f)
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    return props


_CH = ("constructionHistory", "ch")


def _select_objects(names):
    shim = _shim()
    obs = [shim._object(n) for n in names]
    po = import_module(MODULE + ".operators.pick_order")
    vl, scene = bpy.context.view_layer, bpy.context.scene
    _activate(obs[:1])
    po._sync(scene, vl)
    for o in obs[1:]:                 # picked one by one: the kit's pick order (Maya's lead last)
        o.select_set(True)
        vl.objects.active = o
        po._sync(scene, vl)
    return obs


# --- batch 2 (scenarios 130+): Create menu, Select / Modify / Skeleton menu items -------------------------------------

def _xyz(prefix):
    return lambda v: {prefix + a: float(x) for a, x in zip("XYZ", v)}


# Maya flag -> makeNurb* node attribute(s) (prim_nodes); a converter returning a dict sets several attributes
_NURBS_FLAGS = {("radius", "r"): "radius", ("sections", "s"): "sections", ("spans", "nsp"): "spans",
                ("degree", "d"): "degree", ("heightRatio", "hr"): "heightRatio", ("sweep", "sw"): "sweep",
                ("startSweep", "ssw"): "startSweep", ("endSweep", "esw"): "endSweep",
                ("width", "w"): "width", ("lengthRatio", "lr"): "lengthRatio",
                ("patchesU", "u"): "patchesU", ("patchesV", "v"): "patchesV",
                ("sideLength1", "sl1"): "sideLength1", ("sideLength2", "sl2"): "sideLength2",
                ("spansPerSide", "sps"): "spansPerSide", ("minorSweep", "msw"): "minorSweep",
                ("axis", "ax"): _xyz("axis"), ("pivot", "p"): _xyz("pivot"),
                ("normal", "nr"): _xyz("normal"), ("center", "c"): _xyz("center")}


def _nurbs_prim(kind):
    """Create > NURBS Primitives (prim_history.create_object, the Create menu's builder) with the option flags as
    node attributes."""
    def fn(*args, **kw):
        shim = _shim()
        ph = import_module(MODULE + ".operators.prim_history")
        name = _flags(kw, "name", "n")
        values = {}
        for flags, attr in _NURBS_FLAGS.items():
            v = _flags(kw, *flags)
            if v is None:
                continue
            values.update(attr(v) if callable(attr) else {attr: v})
        _map_flags(kind, kw, {}, _CH + ("object", "o", "polygon", "po"))
        if kind == 'NURBS_TORUS':
            values.setdefault("heightRatio", 2.0)      # the torus command's default (the Create menu's: 0.5)
        node_type = ph.KIND_NODES[kind][0]
        known = import_module(MODULE + ".operators.prim_shapes").defaults(node_type)
        bad = sorted(k for k in values if k not in known)
        if bad:
            raise TypeError("Invalid flag '%s'" % bad[0])
        ob = ph.create_object(bpy.context, kind, values)
        shim.new_rotation_mode(ob)
        node = ph.node_dict(ph.owner_of(ob))["name"]
        if name:
            shim.set_name(ob, name)
        shim._select_only([ob])
        return [ob.name, node]
    return fn


def _light(kind):
    """Create > Lights (allset.create): returns the shape name like Maya's pointLight / spotLight / ..."""
    def fn(*args, **kw):
        shim = _shim()
        name = _flags(kw, "name", "n")
        intensity = _flags(kw, "intensity", "i")
        rgb = _flags(kw, "rgb")
        _map_flags(kind, kw, {})
        before = set(bpy.data.objects)
        _call("allset.create", {"kind": kind})
        ob = next(o for o in bpy.data.objects if o not in before)
        if name:
            shim.set_name(ob, name)
        shape = shim.shape_of(ob) or ob.name
        if intensity is not None:
            shim.setAttr(shape + ".intensity", float(intensity))
        if rgb is not None:
            ob.data.color = tuple(float(c) for c in rgb)
        return shape
    return fn


def _mel_create(kind):
    def fn(text):
        _call("allset.create", {"kind": kind})
    return fn


def _mel_menu(path, props=None):
    def fn(text):
        opid, base = _menu_op(path)
        base.update(props or {})
        _call(opid, base)
    return fn


def _mel_search_replace(text):
    """Modify > Search and Replace Names (allset.search_replace_names): searchReplaceNames "a" "b" "all"."""
    parts = re.findall(r'"([^"]*)"', text)
    scope = {"all": 'ALL', "hierarchy": 'HIERARCHY', "selected": 'SELECTED'}[parts[2]]
    _call("allset.search_replace_names", {"search": parts[0], "replace": parts[1], "scope": scope})


def align(*args, **kw):
    """Modify > Snap Align Objects > Align Objects (allset.align_objects): min / mid / max on world axes, to the whole
    selection (the operator has no align-to-lead or distribute option)."""
    modes = {}
    for ax in "xyz":
        v = _flags(kw, ax)
        if v is not None:
            modes[ax] = str(v)
    _map_flags("align", kw, {})
    if not modes or len(set(modes.values())) != 1 or next(iter(modes.values())) not in ("min", "mid", "max"):
        raise TypeError("Invalid flag 'x/y/z %s'" % sorted(set(modes.values())))
    _select_objects(list(_flatten(args)))
    _call("allset.align_objects", {"mode": next(iter(modes.values())).upper(), "axis_x": "x" in modes,
                                   "axis_y": "y" in modes, "axis_z": "z" in modes})


def _bones():
    return [(o.name, b.name) for o in bpy.data.objects if o.type == 'ARMATURE' for b in o.data.bones]


def mirrorJoint(*args, **kw):
    """Skeleton > Mirror Joints (allset.mirror_joints) on the named joint; Maya's planes in Blender axes (Maya XY =
    Blender XZ)."""
    plane = None
    for flags, p in ((("mirrorYZ", "myz"), "YZ"), (("mirrorXY", "mxy"), "XZ"), (("mirrorXZ", "mxz"), "XY")):
        if _flags(kw, *flags):
            plane = p
    behavior = _flags(kw, "mirrorBehavior", "mb", default=False)
    sr = _flags(kw, "searchReplace", "sr", default=("", ""))
    _map_flags("mirrorJoint", kw, {})
    if plane is None:
        raise TypeError("Invalid flag 'no mirror plane'")
    shim = _shim()
    shim.select(*args)
    before = set(_bones())
    _call("allset.mirror_joints", {"plane": plane, "function": 'BEHAVIOR' if behavior else 'ORIENTATION',
                                   "search": sr[0], "replace": sr[1]})
    return [b for ob_b in _bones() if ob_b not in before for b in ob_b[1:]]


ADAPTERS.update({
    "sphere": (_nurbs_prim('NURBS_SPHERE'), "prim_history.create_object('NURBS_SPHERE') (Create > NURBS Primitives > Sphere)"),
    "nurbsCube": (_nurbs_prim('NURBS_CUBE'), "prim_history.create_object('NURBS_CUBE') (Create > NURBS Primitives > Cube)"),
    "cylinder": (_nurbs_prim('NURBS_CYLINDER'), "prim_history.create_object('NURBS_CYLINDER') (Create > NURBS Primitives > Cylinder)"),
    "cone": (_nurbs_prim('NURBS_CONE'), "prim_history.create_object('NURBS_CONE') (Create > NURBS Primitives > Cone)"),
    "nurbsPlane": (_nurbs_prim('NURBS_PLANE'), "prim_history.create_object('NURBS_PLANE') (Create > NURBS Primitives > Plane)"),
    "torus": (_nurbs_prim('NURBS_TORUS'), "prim_history.create_object('NURBS_TORUS') (Create > NURBS Primitives > Torus)"),
    "circle": (_nurbs_prim('NURBS_CIRCLE'), "prim_history.create_object('NURBS_CIRCLE') (Create > NURBS Primitives > Circle)"),
    "nurbsSquare": (_nurbs_prim('NURBS_SQUARE'), "prim_history.create_object('NURBS_SQUARE') (Create > NURBS Primitives > Square)"),
    "pointLight": (_light('POINT_LIGHT'), "allset.create POINT_LIGHT (Create > Lights > Point Light)"),
    "spotLight": (_light('SPOT_LIGHT'), "allset.create SPOT_LIGHT (Create > Lights > Spot Light)"),
    "directionalLight": (_light('DIRECTIONAL_LIGHT'), "allset.create DIRECTIONAL_LIGHT (Create > Lights > Directional Light)"),
    "mel:CreateCameraAim": (_mel_create('CAMERA_AIM'), "allset.create CAMERA_AIM (Create > Cameras > Camera and Aim)"),
    "mel:CreateCameraAimUp": (_mel_create('CAMERA_AIM_UP'), "allset.create CAMERA_AIM_UP (Create > Cameras > Camera, Aim and Up)"),
    "mel:InvertSelection": (_mel_menu("Select/Inverse"), "object.select_all INVERT (Select > Inverse)"),
    "mel:searchReplaceNames": (_mel_search_replace, "allset.search_replace_names (Modify > Search and Replace Names)"),
    "mel:GrowPolygonSelectionRegion": (_mel_menu("Select/Grow"), "allset.grow_selection (Select > Grow)"),
    "mel:ShrinkPolygonSelectionRegion": (_mel_menu("Select/Shrink"), "allset.shrink_selection (Select > Shrink)"),
    "align": (align, "allset.align_objects (Modify > Snap Align Objects > Align Objects)"),
    "mirrorJoint": (mirrorJoint, "allset.mirror_joints (Skeleton > Mirror Joints)"),
})


# --- batch 3 (scenarios 330-360): UV texel density, display layers ------------------------------------------------------
# Appended by the batch-3 agent; the stand-ins above are untouched.

def _mel_texel(text):
    """UV Toolkit > Texel Density Get / Set (allset.uv_texel_get / uv_texel_set) on the selected meshes, every
    face: ``texGetTexelDensity <mapSize>`` returns the density; ``texSetTexelDensity <density> <mapSize>``."""
    words = text.replace(";", " ").replace("(", " ").replace(")", " ").replace(",", " ").split()
    get = words[0] == "texGetTexelDensity"
    shim = _shim()
    obs = [o for o in shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("%s: select a mesh" % words[0])
    s = import_module(MODULE + ".operators.uv_tools").settings(bpy.context)
    s.map_size = int(float(words[1] if get else words[2]))
    if not get:
        s.texel_density = float(words[1])
    _activate(obs)
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        bpy.ops.mesh.select_mode(type='FACE')
        bpy.ops.mesh.select_all(action='DESELECT')       # none picked = every shell (the kit's rule)
        _call("allset.uv_texel_get" if get else "allset.uv_texel_set", {})
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')
    return float(s.texel_density) if get else None


def _layer_coll(name):
    dl = import_module(MODULE + ".ui.display_layers")
    for c in dl.layers(bpy.context.scene):
        if c.name == name:
            return c
    raise ValueError("No object matches name: %s" % name)


def _set_active_layer(coll):
    dl = import_module(MODULE + ".ui.display_layers")
    bpy.context.scene.allset_layer_index = dl.layers(bpy.context.scene).index(coll)


def createDisplayLayer(*args, **kw):
    """Layer Editor > Create Layer / Create Layer from Selected (allset.layer_new); -name renames it like Maya."""
    name = _flags(kw, "name", "n")
    empty = bool(_flags(kw, "empty", "e", default=False))
    _flags(kw, "number", "num")
    _flags(kw, "noRecurse", "nr")
    current = _flags(kw, "makeCurrent", "mc")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = list(_flatten(args))
    if names:
        _select_objects(names)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    dl = import_module(MODULE + ".ui.display_layers")
    before = set(dl.layers(bpy.context.scene))
    _call("allset.layer_new", {"selected": not empty})
    coll = [c for c in dl.layers(bpy.context.scene) if c not in before][0]
    if name:
        coll.name = str(name)
    if current:
        _set_active_layer(coll)
    return coll.name


def editDisplayLayerMembers(layer, *args, **kw):
    """Layer Editor > Add Selected Objects (allset.layer_assign) / -q members; ``defaultLayer`` = remove from their
    layer (allset.layer_assign remove)."""
    query = _flags(kw, "query", "q", default=False)
    _flags(kw, "noRecurse", "nr")
    full = _flags(kw, "fullNames", "fn", default=False)
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    if query:
        coll = _layer_coll(layer)
        lj = import_module(MODULE + ".ui.layer_joints")
        mem = [o.name for o in coll.objects] + [j for ns in lj.members(coll, bpy.context.scene).values() for j in ns]
        return mem or None
    names = list(_flatten(args))
    keep = [o.name for o in _shim()._selection()]       # Maya: editing members leaves the selection alone
    try:
        return _edit_layer_members(layer, names)
    finally:
        if keep:
            _select_objects(keep)
        else:
            for o in bpy.context.view_layer.objects:
                o.select_set(False)
        del full


def _edit_layer_members(layer, names):
    obs = _select_objects(names) if names else list(_shim()._selection())
    if layer == "defaultLayer":
        dl = import_module(MODULE + ".ui.display_layers")
        for ob in obs:
            old = dl.layer_of(ob, bpy.context.scene)
            if old is not None:
                _select_objects([ob.name])
                _set_active_layer(old)
                _call("allset.layer_assign", {"remove": True})
        return len(obs)
    _set_active_layer(_layer_coll(layer))
    _select_objects([o.name for o in obs])
    _call("allset.layer_assign", {})
    return len(obs)


ADAPTERS.update({
    "mel:texGetTexelDensity": (_mel_texel, "allset.uv_texel_get (UV Toolkit > Texel Density > Get)"),
    "mel:texSetTexelDensity": (_mel_texel, "allset.uv_texel_set (UV Toolkit > Texel Density > Set)"),
    "createDisplayLayer": (createDisplayLayer, "allset.layer_new (Layer Editor > Create Layer)"),
    "editDisplayLayerMembers": (editDisplayLayerMembers, "allset.layer_assign (Layer Editor > Add Selected Objects)"),
})


# --- batch 4 (scenarios 400-479): workflow chains and remaining menu items ------------------------------------------
# Appended by the batch-4 agent; the stand-ins above are untouched.

def polyMirrorFace(*args, **kw):
    """Mesh > Mirror (allset.mirror) on the named meshes: axis / axisDirection / mirrorAxis (0 bounding box,
    1 object, 2 world) / mirrorPosition / cutMesh / mergeMode / mergeThreshold."""
    ch = _flags(kw, *_CH, default=True)
    axis = int(_flags(kw, "axis", "a", default=0))
    direction = int(_flags(kw, "axisDirection", "ad", default=1))
    where = int(_flags(kw, "mirrorAxis", "ma", default=2))
    offset = float(_flags(kw, "mirrorPosition", "mp", default=0.0))
    cut = bool(_flags(kw, "cutMesh", "cm", default=0))
    merge_mode = int(_flags(kw, "mergeMode", "mm", default=1))
    ttype = int(_flags(kw, "mergeThresholdType", "mtt", default=0))
    thr = float(_flags(kw, "mergeThreshold", "mt", default=0.001))
    for f in ("worldSpace", "ws", "smoothingAngle", "sa", "flipUVs", "fuv"):
        kw.pop(f, None)
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = list(_flatten(args)) or [o.name for o in _shim()._selection()]
    _select_objects(names)
    # Maya (checked in mayapy): -axisDirection 1 copies to the - side and -cutMesh keeps the + side; -mirrorAxis 1
    # is the object's pivot, 0 (bounding box) and 2 (world) both put the plane at -mirrorPosition when called from
    # cmds (the Mirror tool fills mirrorPosition with the bounding-box value itself)
    props = {"cut": cut, "axis": "XYZ"[axis], "direction": 'NEGATIVE' if direction == 1 else 'POSITIVE',
             "position": 'OBJECT' if where == 1 else 'WORLD', "offset": offset,
             "combine": True, "merge": merge_mode != 0, "auto_threshold": ttype == 0, "threshold": thr}
    _call("allset.mirror", props)
    del ch
    return ["polyMirror1"]


def _mel_selected_menu(path):
    """A mel runtime command run as the Maya menu item on the current object selection."""
    def fn(text):
        names = [o.name for o in _shim()._selection()]
        _select_objects(names)
        opid, props = _menu_op(path)
        _call(opid, props)
    return fn


ADAPTERS.update({
    "polyMirrorFace": (polyMirrorFace, "allset.mirror (Mesh > Mirror)"),
    "mel:ConvertInstanceToObject": (_mel_selected_menu("Modify/Convert/Instance to Object"),
                                    "allset.instance_to_object (Modify > Convert > Instance to Object)"),
    "mel:performSmoothMeshPreviewToPolygon": (_mel_selected_menu("Modify/Convert/Smooth Mesh Preview to Polygons"),
                                              "allset.smooth_to_polygons (Modify > Convert > Smooth Mesh Preview to Polygons)"),
})


# --- batch 5 (scenarios 500-611): display, deformers, constraints ------------------------------------------------------
# Appended by the batch-5 agent; the stand-ins above are untouched.

def _b5_names(args):
    names = list(_flatten(args))
    return names or [o.name for o in _shim()._selection()]


def _b5_maya_vec(v):
    """A Maya-axes direction (Y up) as Blender axes (Maya Y = Blender Z, Maya Z = -Blender Y)."""
    return (float(v[0]), -float(v[2]), float(v[1]))


def _b5_keep_selection(fn):
    """Maya commands given explicit objects leave the selection alone; the menu items select their inputs."""
    def run(*args, **kw):
        shim = _shim()
        sel = [o.name for o in shim._selection()]
        try:
            return fn(*args, **kw)
        finally:
            if sel:
                shim.select(sel, replace=True)
            else:
                shim.select(clear=True)
    run.__doc__ = fn.__doc__
    return run


def _b5_new_modifier(ob, before):
    new = [m.name for m in ob.modifiers if m.name not in before]
    return new[-1] if new else None


def _b5_deformer_menu(path, flag_attrs=None, base=None):
    """A Deform menu item (default options) on the named meshes; flags in ``flag_attrs`` ({flag: Maya attr}) are set
    afterwards with the shim's setAttr on the new node, like editing the node in the Attribute Editor."""
    def fn(*args, **kw):
        sets = {}
        for flag, attr in (flag_attrs or {}).items():
            v = kw.pop(flag, None)
            if v is not None:
                sets[attr] = v
        for f in ("name", "n"):
            if f in kw:
                raise TypeError("Invalid flag '%s'" % f)
        if kw:
            raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
        names = _b5_names(args)
        obs = _select_objects(names)
        before = {o.name: {m.name for m in o.modifiers} for o in obs}
        opid, props = _menu_op(path)
        _call(opid, props)
        node = None
        for o in obs:
            node = _b5_new_modifier(o, before[o.name]) or node
        if node is None:
            raise RuntimeError("adapter: %s made no modifier" % path)
        for attr, v in sets.items():
            _shim().setAttr(node + "." + attr, v)
        return [node]
    return fn


def softMod(*args, **kw):
    """Deform > Soft Modification (allset.soft_mod) on the named mesh: -falloffRadius; -falloffCenter sets the hook's
    falloff centre (the handle stays where the menu item puts it, at translate 0 like Maya's; Maya also puts the
    handle's pivot at the centre, which a Blender empty can't have)."""
    radius = float(_flags(kw, "falloffRadius", "fr", default=5.0))
    centre = _flags(kw, "falloffCenter", "fc")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = _b5_names(args)
    obs = _select_objects(names[:1])
    ob = obs[0]
    before = {m.name for m in ob.modifiers}
    _call("allset.soft_mod", {"radius": radius})
    node = _b5_new_modifier(ob, before)
    md = ob.modifiers[node]
    handle = md.object
    if centre is not None:
        from mathutils import Vector
        c = Vector(_b5_maya_vec(centre)) * _shim().linear_factor()
        md.center = ob.matrix_world.inverted_safe() @ c
    bpy.context.view_layer.update()
    return [node, handle.name]


_B5_PW = {}


def proximityWrap(*args, **kw):
    """Deform > Proximity Wrap: ``proximityWrap <driven>`` only records the driven mesh (Maya makes the node with no
    driver); ``-edit -addDrivers <shape>`` runs the kit's menu item (driven, then driver selected)."""
    edit = _flags(kw, "edit", "e")
    drivers = _flags(kw, "addDrivers", "ad")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = list(_flatten(args))
    if not edit:
        name = import_module(MODULE + ".operators.deformers").new_name("proximityWrap")
        _B5_PW[name] = names
        return [name]
    shim = _shim()
    driven = _B5_PW[names[0]]
    drv = []
    for d in _flatten([drivers]):
        ob = shim._object(d)
        drv.append(ob.name)
    _select_objects(driven + drv)
    opid, props = _menu_op("Deform/Proximity Wrap")
    _call(opid, props)
    return None


def geometryConstraint(*args, **kw):
    """Constrain > Geometry (allset.constrain SHRINKWRAP): targets, then the constrained object last."""
    w = _flags(kw, "weight", "w")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = list(_flatten(args))
    _select_objects(names)
    opid, props = _menu_op("Constrain/Geometry")
    _call(opid, props)
    del w
    return ["%s_geometryConstraint1" % names[-1]]


def _b5_surface_con(kind):
    def fn(*args, **kw):
        props = {}
        aim = _flags(kw, "aimVector", "aim")
        up = _flags(kw, "upVector", "u")
        wut = _flags(kw, "worldUpType", "wut")
        wuv = _flags(kw, "worldUpVector", "wu")
        w = _flags(kw, "weight", "w")
        if kw:
            raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
        if wuv is not None and tuple(float(x) for x in wuv) != (0.0, 1.0, 0.0):
            raise TypeError("Invalid flag 'worldUpVector'")      # the operator has only the scene's up
        if wut not in (None, "vector", "scene", "none"):
            raise TypeError("Invalid flag 'worldUpType'")
        if aim is not None:
            props["aim_vector"] = _b5_maya_vec(aim)
        if up is not None:
            props["up_vector"] = _b5_maya_vec(up)
        if wut is not None:
            props["world_up_type"] = {"vector": "Vector", "scene": "Scene up", "none": "None"}[wut]
        if w is not None:
            props["weight"] = float(w)
        names = list(_flatten(args))
        _select_objects(names)
        _call("allset.%s_constraint" % kind, props)
        return ["%s_%sConstraint1" % (names[-1], kind)]
    return fn


def _b5_visibility(action, sel_action=None):
    """Display > Hide / Show items (allset.visibility) on the named objects (-all: the All item)."""
    def fn(*args, **kw):
        everything = _flags(kw, "all", "a")
        if kw:
            raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
        if everything:
            _call("allset.visibility", {"action": sel_action})
            return None
        _select_objects(list(_flatten(args)))
        _call("allset.visibility", {"action": action})
        return None
    return fn


ADAPTERS.update({
    "deltaMush": (_b5_deformer_menu("Deform/Delta Mush", {"smoothingIterations": "smoothingIterations",
                                                          "si": "smoothingIterations",
                                                          "smoothingStep": "smoothingStep", "ss": "smoothingStep"}),
                  "allset.deformer DELTA_MUSH (Deform > Delta Mush); flags set with setAttr afterwards"),
    "tension": (_b5_deformer_menu("Deform/Tension"), "allset.deformer_tss TENSION (Deform > Tension)"),
    "softMod": (softMod, "allset.soft_mod (Deform > Soft Modification); -falloffCenter places the handle"),
    "proximityWrap": (proximityWrap, "allset.deformer PROXIMITY_WRAP (Deform > Proximity Wrap) at -addDrivers"),
    "mel:CreateWrap": (_mel_selected_menu("Deform/Wrap"), "allset.deformer WRAP (Deform > Wrap)"),
    "mel:CreateShrinkWrap": (_mel_selected_menu("Deform/ShrinkWrap"), "allset.deformer SHRINK_WRAP (Deform > Shrink Wrap)"),
    "mel:CreateJiggleDeformer": (_mel_selected_menu("Deform/Jiggle/Jiggle Deformer"), "allset.jiggle (Deform > Jiggle)"),
    "geometryConstraint": (_b5_keep_selection(geometryConstraint), "allset.constrain SHRINKWRAP (Constrain > Geometry)"),
    "normalConstraint": (_b5_keep_selection(_b5_surface_con("normal")), "allset.normal_constraint (Constrain > Normal)"),
    "tangentConstraint": (_b5_keep_selection(_b5_surface_con("tangent")), "allset.tangent_constraint (Constrain > Tangent)"),
    "hide": (_b5_keep_selection(_b5_visibility('HIDE', 'HIDE_ALL')), "allset.visibility HIDE (Display > Hide > Hide Selection)"),
    "showHidden": (_b5_keep_selection(_b5_visibility('SHOW_SELECTED', 'SHOW_ALL')),
                   "allset.visibility SHOW_SELECTED / SHOW_ALL (Display > Show > Show Selection / All)"),
})


def snapKey(*args, **kw):
    """Key > Snap Keys (allset.time_keys SNAP, default options: time multiple 1, all keys) on the named objects.
    -attribute is accepted (the batch-5 scenarios key only that attribute); -valueMultiple has no menu equivalent."""
    tm = float(_flags(kw, "timeMultiple", "tm", default=1.0))
    _flags(kw, "attribute", "at")
    if tm != 1.0:
        raise TypeError("Invalid flag 'timeMultiple'")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    _select_objects(list(_flatten(args)))
    opid, props = _menu_op("Key/Snap Keys")
    _call(opid, props)
    return 1


ADAPTERS.update({
    "snapKey": (_b5_keep_selection(snapKey), "allset.time_keys SNAP (Key > Snap Keys, time multiple 1)"),
})


# --- batch 6 (scenarios 620-746): Curves / Surfaces menus, remaining Edit Mesh items, normals, UV sets -------------
# Appended by the batch-6 agent; the stand-ins above are untouched. Curve / surface items run the kit's operators on
# the named curves (selection order = the kit's pick order); flags with no kit equivalent raise "Invalid flag".


def _b6_mod(name):
    return import_module(MODULE + "." + name)


def _b6_strip(names):
    """Object names from 'crv', 'crv.u[0.5]', 'crv.cv[*]' (in order, no repeats)."""
    out = []
    for n in names:
        base = str(n).split(".")[0]
        if base not in out:
            out.append(base)
    return out


def _b6_reject(cmd, kw, allowed):
    """Pop Maya flags at their default / harmless value (``allowed``: {flag: accepted values or None = any});
    anything else is an unknown flag."""
    for f in list(kw):
        if f in allowed:
            ok = allowed[f]
            v = kw.pop(f)
            if ok is not None and v not in ok:
                raise TypeError("Invalid flag '%s'" % f)
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])


def _b6_new_objects(before):
    return [o for o in bpy.data.objects if o.name not in before]


def _b6_run_on_curves(names, opid, props, edit=False):
    """Select the curve objects (pick order), run ``opid``; ``edit``: in Edit Mode with every point selected.
    Returns the objects the operator made."""
    obs = _select_objects(names)
    before = {o.name for o in bpy.data.objects}
    if edit:
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.curve.select_all(action='SELECT')
    try:
        _call(opid, props)
    finally:
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
    made = _b6_new_objects(before)
    _shim()._select_only(made or obs)
    return made, obs


_B6_CH = {"ch": None, "constructionHistory": None, "caching": None, "cch": None}


# rebuildCurve ... reverseSurface: native in the kit's shim now (command_line/cmds_curve_ops.py)


def _b6_maya_point(v, deriv=False):
    shim = _shim()
    f = shim.linear_factor()
    return [x / f for x in shim.to_maya(v, "LOC")]


# polySpinEdge, polyMoveVertex / Edge / Facet, polySlideEdge, polyDuplicateEdge, polyNormalPerVertex, polyUVSet,
# transferAttributes: native in the kit's shim now (command_line/cmds_poly_ops4.py)


# --- batch 7 (scenarios 750-826): units / time, Cache (Alembic), Audio, light linking, skin layers, keys, rig ----------
# Appended by the batch-7 agent; the stand-ins above are untouched. Each runs the kit's menu operator (or the kit
# function that operator runs) for the Maya command; Maya flags with no kit equivalent raise "Invalid flag".

import os as _b7_os
import shlex as _b7_shlex


def _b7_mod(name):
    return import_module(MODULE + "." + name)


def loadPlugin(*args, **kw):
    """Maya plug-ins (AbcExport / AbcImport ...): the kit has its translators built in; nothing to load."""
    return list(_flatten(args)) or None


# Alembic (Cache > Alembic Cache). The kit's Export Selection to Alembic (allset.file_export_selection ABC = the Maya
# preset: cm, Y up) has no frame range / UV / world-space options; the stand-in runs the same writer (file_io.write
# with export_args) and passes Blender's own Alembic options for them: -frameRange = start / end, -uvWrite = uvs
# (Blender writes UVs unless told not to), -worldSpace = flatten. -stripNamespaces has no Blender option.
# Files go to out/b7abc/ (Maya's goldens wrote parity/files/b7_*.abc).

_B7_ABC_DIR = _b7_os.path.join(_b7_os.path.dirname(_b7_os.path.abspath(__file__)), "out", "b7abc")


def _b7_abc_path(path):
    _b7_os.makedirs(_B7_ABC_DIR, exist_ok=True)
    return _b7_os.path.join(_B7_ABC_DIR, _b7_os.path.basename(path))


def AbcExport(*args, **kw):
    job = _flags(kw, "jobArg", "j")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    toks = _b7_shlex.split(job if isinstance(job, str) else " ".join(job))
    start = end = None
    uvs = world = False
    roots, path = [], None
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in ("-frameRange", "-fr"):
            start, end = int(float(toks[i + 1])), int(float(toks[i + 2]))
            i += 3
            continue
        if t in ("-uvWrite", "-uv"):
            uvs = True
        elif t in ("-worldSpace", "-ws"):
            world = True
        elif t in ("-root", "-rt"):
            roots.append(toks[i + 1])
            i += 1
        elif t in ("-file", "-f"):
            path = toks[i + 1]
            i += 1
        else:
            raise TypeError("Invalid flag '%s'" % t.lstrip("-"))
        i += 1
    if path is None:
        raise RuntimeError("AbcExport: no -file")
    fio = _b7_mod("operators.file_io")
    units = _b7_mod("operators.units")
    dag = _b7_mod("operators.dag")
    shapes = _b7_mod("operators.control_shapes")
    ctx = bpy.context
    scene = ctx.scene
    if roots:
        _select_objects([r.rsplit("|", 1)[-1] for r in roots])
    k = units.maya_unit(scene)
    op, a = fio.export_args('ABC', k, bool(roots), True)
    f = scene.frame_current
    a.update(start=start if start is not None else f, end=end if end is not None else f, uvs=uvs, flatten=world)
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    with dag.selected_hierarchy(ctx), shapes.excluded(scene, ctx.view_layer):
        fio.write(ctx, 'ABC', _b7_abc_path(path), op, a, True, k)
    scene.frame_set(f)
    return None


def AbcImport(*args, **kw):
    """File > Import (allset.file_import, Best Guess, Maya Units and Axes) of the file AbcExport wrote; -mode import
    only (open / replace have no kit equivalent here)."""
    mode = _flags(kw, "mode", "m", default="import")
    if mode != "import" or kw:
        raise TypeError("Invalid flag '%s'" % (sorted(kw)[0] if kw else "mode"))
    path = _b7_abc_path(list(_flatten(args))[0])
    res = bpy.ops.allset.file_import('EXEC_DEFAULT', filepath=path, import_type='AUTO', maya_conversion=True)
    if 'FINISHED' not in res:
        raise RuntimeError("allset.file_import: %s" % sorted(res))
    bpy.context.view_layer.update()
    return path


# Audio > Import Audio (allset.import_audio): a Video Sequencer sound strip at the start of the time slider. Maya's
# audio node = the strip: offset = the first frame heard (frame_final_start), sourceStart / sourceEnd = the trimmed
# part of the clip in frames (frame_offset_start / frame_duration - frame_offset_end).

def _b7_strips():
    se = bpy.context.scene.sequence_editor
    if se is None:
        return []
    return [s for s in _b7_mod("compat").strips(se) if s.type == 'SOUND']


def _b7_strip(name):
    name = str(name)
    for s in _b7_strips():
        if s.name == name or _b7_os.path.splitext(s.name)[0] == name:
            return s
    raise ValueError("No object matches name: %s" % name)


def _b7_set_trim(s, offset=None, ss=None, se=None):
    full = s.frame_duration
    cur_off = s.frame_final_start
    if ss is not None:
        s.frame_offset_start = float(ss)
    if se is not None:
        s.frame_offset_end = float(full - float(se))
    if offset is None:
        offset = cur_off
    s.frame_start = float(offset) - s.frame_offset_start


def sound(*args, **kw):
    q = _flags(kw, "query", "q", default=False)
    e = _flags(kw, "edit", "e", default=False)
    fname = _flags(kw, "file", "f")
    name = _flags(kw, "name", "n")
    offset = _flags(kw, "offset", "o")
    ss = _flags(kw, "sourceStart", "ss")
    se = _flags(kw, "sourceEnd", "se")
    want = {k: _flags(kw, k, s) for k, s in (("length", "l"), ("endTime", "et"))}
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    names = list(_flatten(args))
    if q:
        s = _b7_strip(names[0])
        fps = 1.0
        if offset:
            return float(s.frame_final_start)
        if want["length"]:
            return float(s.frame_duration) * fps
        if want["endTime"]:
            return float(s.frame_final_end)
        if ss:
            return float(s.frame_offset_start)
        if se:
            return float(s.frame_duration - s.frame_offset_end)
        raise TypeError("sound -q: no flag")
    if e:
        s = _b7_strip(names[0])
        _b7_set_trim(s, offset, ss, se)
        return None
    before = {s.name for s in _b7_strips()}
    res = bpy.ops.allset.import_audio('EXEC_DEFAULT', filepath=str(fname))
    if 'FINISHED' not in res:
        raise RuntimeError("allset.import_audio: %s" % sorted(res))
    s = next(x for x in _b7_strips() if x.name not in before)
    if name:
        s.name = str(name)
    if offset is not None or ss is not None or se is not None:
        _b7_set_trim(s, offset, ss, se)
    return s.name


# Lighting/Shading > Make / Break Light (Shadow) Links: Blender light linking (object.light_linking_receivers_link /
# blockers_link, INCLUDE / EXCLUDE, active light + selected objects). Queries read Blender's linking: a light with no
# collection lights everything; with one, its Include objects only, or (no Include entries) all but its Exclude ones.

def _b7_link_coll(light, shadow):
    ll = getattr(light, "light_linking", None)
    if ll is None:
        return None
    return ll.blocker_collection if shadow else ll.receiver_collection


def _b7_linked(light, ob, shadow=False):
    coll = _b7_link_coll(light, shadow)
    if coll is None:
        return True
    states = {}
    for o, child in zip(coll.objects, coll.collection_objects):     # same order (Blender's light linking API)
        states[o.name] = child.light_linking.link_state
    if ob.name in states:
        return states[ob.name] == 'INCLUDE'
    return 'INCLUDE' not in states.values()


def _b7_geo():
    return [o for o in bpy.context.view_layer.objects if o.type in ('MESH', 'CURVE', 'SURFACE', 'META', 'FONT')]


def _b7_lights():
    return [o for o in bpy.context.view_layer.objects if o.type == 'LIGHT']


def lightlink(*args, **kw):
    q = _flags(kw, "query", "q", default=False)
    make = _flags(kw, "make", "m", default=False)
    brk = _flags(kw, "b", "break", default=False)
    light = _flags(kw, "light", "l")
    obj = _flags(kw, "object", "o")
    shadow = bool(_flags(kw, "shadow", "sh", default=False))
    shapes = _flags(kw, "shapes", "shp", default=True)
    transforms = _flags(kw, "transforms", "t", default=True)
    sets = _flags(kw, "sets", default=True)
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    shim = _shim()
    if q:
        if shapes or sets or not transforms:
            raise TypeError("Invalid flag 'shapes'")       # only transform names are listed by the stand-in
        if light is not None:
            L = shim._object(light)
            return sorted(o.name for o in _b7_geo() if _b7_linked(L, o, shadow))
        ob = shim._object(obj)
        return sorted(L.name for L in _b7_lights() if _b7_linked(L, ob, shadow))
    if not (make or brk) or light is None or obj is None:
        raise RuntimeError("lightlink: -make / -break with -light and -object")
    lights = [shim._object(n) for n in _flatten([light])]
    objs = [shim._object(n) for n in _flatten([obj])]
    path = ("Lighting/Shading/%s %s Links" % ("Make" if make else "Break", "Shadow" if shadow else "Light"))
    opid, props = _menu_op(path)
    for L in lights:
        _select_objects([o.name for o in objs] + [L.name])     # the light active (lead)
        _call(opid, props)
    return None


# Skin > Initialize / Delete Skin Layers run as menu items (mel); ngst2Layers is in the kit's shim
# (command_line/cmds_skinlayer_ops.py).

# Key menu / Channel Box: Mute Selected (allset.cb_mute: the channel's F-curve muted, the value stays where it was),
# Playback > Next / Previous Key (allset.key_jump; first / last from the same Time Slider key list).

_B7_SHORT = {"translateX": "tx", "translateY": "ty", "translateZ": "tz", "rotateX": "rx", "rotateY": "ry",
             "rotateZ": "rz", "scaleX": "sx", "scaleY": "sy", "scaleZ": "sz", "visibility": "v"}


def _b7_channel(plug):
    node, attr = str(plug).split(".", 1)
    return _shim()._object(node), _B7_SHORT.get(attr, attr)


def mute(*args, **kw):
    q = _flags(kw, "query", "q", default=False)
    disable = _flags(kw, "disable", "d", default=False)
    _flags(kw, "force", "f")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    cbv = _b7_mod("ui.cb_values")
    plugs = list(_flatten(args))
    if q:
        ob, key = _b7_channel(plugs[0])
        fcs = cbv.channel_fcurves(ob, key)
        return bool(fcs and all(fc.mute for fc in fcs)) if fcs else None
    out = []
    for p in plugs:
        if "." not in str(p):
            raise TypeError("Invalid flag 'object'")      # whole-object mute: not mapped
        ob, key = _b7_channel(p)
        for fc in cbv.channel_fcurves(ob, key):
            fc.mute = not disable                         # what Channel Box > Mute Selected does (_act_mute)
        out.append("mute_%s_%s" % (ob.name, str(p).split(".", 1)[1]))
    return None if disable else out


def findKeyframe(*args, **kw):
    which = _flags(kw, "which", "w", default="next")
    t = _flags(kw, "time", "t")
    if _flags(kw, "attribute", "at") is not None:
        raise TypeError("Invalid flag 'attribute'")       # the Time Slider jumps over every key shown
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    shim = _shim()
    scene = bpy.context.scene
    names = list(_flatten(args))
    keep_sel = [o.name for o in shim._selection()]
    keep_frame = scene.frame_current
    if names:
        _select_objects(names)
    try:
        times = sorted(set(shim.keyframe(names or None, q=True, timeChange=True) or []))
        if which in ("first", "last"):
            return float(times[0] if which == "first" else times[-1]) if times else None
        if t is not None:
            tt = t[0] if isinstance(t, (list, tuple)) else t
            scene.frame_set(int(tt))
        res = bpy.ops.allset.key_jump('EXEC_DEFAULT', next=(which == "next"))
        return float(scene.frame_current) if 'FINISHED' in res else float(scene.frame_current)
    finally:
        scene.frame_set(keep_frame)
        if keep_sel:
            shim.select(keep_sel, replace=True)
        else:
            shim.select(clear=True)


# Constrain > Rivet: the kit's menu item is Blender's Vertex Parent (object.vertex_parent_set: the selected objects
# follow one vertex, or three). Maya's Rivet makes the locator itself: the stand-in makes a locator (pinOutput) at the
# vertex / face centre, then vertex-parents it (a face: its first three vertices).

def _b7_rivet(text):
    shim = _shim()
    comps = shim.ls(selection=True, flatten=True) or []
    import bmesh
    import re as _re
    made = []
    for comp in comps:
        m = _re.match(r"(.+)\.(vtx|f)\[(\d+)\]$", str(comp))
        if not m:
            raise RuntimeError("Rivet: select vertices or faces (%s)" % comp)
        ob = shim._object(m.group(1))
        idx = int(m.group(3))
        me = ob.data
        if m.group(2) == "vtx":
            verts = [idx]
        else:
            verts = list(me.polygons[idx].vertices)
        pts = [shim.pointPosition("%s.vtx[%d]" % (ob.name, v), world=True) for v in verts]
        centre = [sum(p[i] for p in pts) / len(pts) for i in range(3)]
        parent_verts = verts[:1] if len(verts) == 1 else verts[:3]
        loc = shim.spaceLocator(n="pinOutput")[0]
        shim.move(centre[0], centre[1], centre[2], loc, absolute=True)
        lob = shim._object(loc)
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        lob.select_set(True)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.mode_set(mode='EDIT')
        bm = bmesh.from_edit_mesh(me)
        bm.verts.ensure_lookup_table()
        for v in bm.verts:
            v.select_set(False)
        for f in bm.faces:
            f.select_set(False)
        for e in bm.edges:
            e.select_set(False)
        for v in parent_verts:
            bm.verts[v].select_set(True)
        bm.select_flush_mode()
        bmesh.update_edit_mesh(me)
        opid, props = _menu_op("Constrain/Rivet")
        try:
            _call(opid, props)
        finally:
            bpy.ops.object.mode_set(mode='OBJECT')
        made.append(loc)
    shim._select_only([shim._object(n) for n in made])
    return made


def _b7_menu_here(path):
    """A mel runtime command run as the Maya menu item on the current selection as it is (components too)."""
    def fn(text):
        opid, props = _menu_op(path)
        _call(opid, props)
    return fn


ADAPTERS.update({
    "loadPlugin": (loadPlugin, "no-op (the kit's translators are built in)"),
    "AbcExport": (AbcExport, "the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > "
                             "Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace"),
    "AbcImport": (AbcImport, "allset.file_import (File > Import, Best Guess, Maya Units and Axes)"),
    "sound": (sound, "allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd "
                     "move / trim the strip"),
    "lightlink": (_b5_keep_selection(lightlink), "object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break "
                             "Light / Shadow Links); queries read Blender's light linking"),
    "mel:InitializeSkinLayers": (_mel_selected_menu("Skin/Initialize Skin Layers"),
                                 "allset.skin_layers_init (Skin > Initialize Skin Layers)"),
    "mel:DeleteSkinLayers": (_mel_selected_menu("Skin/Delete Skin Layers"),
                             "allset.skin_layers_delete (Skin > Delete Skin Layers)"),
    "mute": (mute, "Channel Box > Mute Selected (allset.cb_mute: F-curve mute)"),
    "findKeyframe": (findKeyframe, "allset.key_jump (Playback > Next / Previous Key); first / last from the keys"),
    "mel:Rivet": (_b7_menu_here("Constrain/Rivet"), "allset.rivet (Constrain > Rivet: a uvPin node driving a new "
                                                    "pinOutput locator per selected component)"),
    "mel:ProximityPin": (_mel_selected_menu("Constrain/Proximity Pin"),
                         "allset.proximity_pin (Constrain > Proximity Pin, default options)"),
    "mel:ClosestPointOn": (_mel_selected_menu("Constrain/Closest Point"),
                           "allset.closest_point (Constrain > Closest Point: cpConstraintIn / cpConstraintPos "
                           "locators)"),
    "mel:RemoveConstraintTarget": (_mel_selected_menu("Constrain/Remove Target"),
                                   "allset.remove_constraint_target (Constrain > Remove Target)"),
})


# --- batch 8 (scenarios 830-1042): coverage of untested menu items -------------------------------------------------
# Appended by the batch-8 agent; the stand-ins above are untouched. Menu runtime commands (maya.mel.eval) and a few
# commands the shim lacks run the kit's menu operator for that item (ui/menu_map.MAP), default options.

def _b8_mel(path, how):
    """'menu': run as is; 'sel': on the current object selection (kit pick order); 'here': on the current
    (component) selection as it is."""
    if how == "sel":
        return _mel_selected_menu(path)
    if how == "here":
        return _b7_menu_here(path)
    return _mel_menu(path)


_B8_MEL = {
    "DeleteAllJoints": ("Edit/Delete All by Type/Joints", "menu"),
    "DeleteAllIKHandles": ("Edit/Delete All by Type/IK Handles", "menu"),
    "DeleteAllClusters": ("Edit/Delete All by Type/Clusters", "menu"),
    "DeleteAllLattices": ("Edit/Delete All by Type/Lattices", "menu"),
    "DeleteAllNonLinearDeformers": ("Edit/Delete All by Type/Nonlinears", "menu"),
    "DeleteAllWires": ("Edit/Delete All by Type/Wires", "menu"),
    "DeleteAllCameras": ("Edit/Delete All by Type/Cameras", "menu"),
    "DeleteAllLights": ("Edit/Delete All by Type/Lights", "menu"),
    "SelectAll": ("Select/All", "menu"),
    "SelectAllJoints": ("Select/All by Type/Joints", "menu"),
    "SelectAllGeometry": ("Select/All by Type/Geometry", "menu"),
    "SelectAllNURBSCurves": ("Select/All by Type/NURBS Curves", "menu"),
    "SelectAllNURBSSurfaces": ("Select/All by Type/NURBS Surfaces", "menu"),
    "SelectAllPolygonGeometry": ("Select/All by Type/Polygon Geometry", "menu"),
    "SelectAllLights": ("Select/All by Type/Lights", "menu"),
    "SelectAllIKHandles": ("Select/All by Type/IK Handles", "menu"),
    "SelectAllClusters": ("Select/All by Type/Clusters", "menu"),
    "SelectAllLattices": ("Select/All by Type/Lattices", "menu"),
    "GrowLoopPolygonSelectionRegion": ("Select/Grow Along Loop", "here"),
    "ShrinkLoopPolygonSelectionRegion": ("Select/Shrink Along Loop", "here"),
    "SelectContiguousEdges": ("Select/Contiguous Edges", "here"),
    "SelectEdgeLoopSp": ("Select/Convert Selection/To Edge Loop", "here"),
    "SelectEdgeRingSp": ("Select/Convert Selection/To Edge Ring", "here"),
    "ConvertSelectionToVertices": ("Select/Convert Selection/To Vertices", "here"),
    "ConvertSelectionToEdges": ("Select/Convert Selection/To Edges", "here"),
    "ConvertSelectionToFaces": ("Select/Convert Selection/To Faces", "here"),
    "ConvertSelectionToUVs": ("Select/Convert Selection/To UVs", "here"),
    "ConvertSelectionToVertexPerimeter": ("Select/Convert Selection/To Vertex Perimeter", "here"),
    "ConvertSelectionToEdgePerimeter": ("Select/Convert Selection/To Edge Perimeter", "here"),
    "ConvertSelectionToFacePerimeter": ("Select/Convert Selection/To Face Perimeter", "here"),
    "ConvertSelectionToContainedEdges": ("Select/Convert Selection/To Contained Edges", "here"),
    "ConvertSelectionToContainedFaces": ("Select/Convert Selection/To Contained Faces", "here"),
    "ConvertSelectionToShell": ("Select/Convert Selection/To Shell", "here"),
    "ConvertSelectionToUVShell": ("Select/Convert Selection/To UV Shell", "here"),
    "ConvertSelectionToUVShellBorder": ("Select/Convert Selection/To UV Shell Border", "here"),
    "ConvertSelectionToUVPerimeter": ("Select/Convert Selection/To UV Perimeter", "here"),
    "ConvertSelectionToUVEdgeLoop": ("Select/Convert Selection/To UV Edge Loop", "here"),
    "SelectCurveCVsAll": ("Select/All CVs", "here"),
    "SelectCurveCVsFirst": ("Select/First CV", "here"),
    "SelectCurveCVsLast": ("Select/Last CV", "here"),
    "SelectSurfaceBorder": ("Select/Surface Border", "here"),
    "SelectCVSelectionBoundary": ("Select/CV Selection Boundary", "here"),
    "BendCurves": ("Curves/Bend", "sel"),
    "CurlCurves": ("Curves/Curl", "sel"),
    "ScaleCurvature": ("Curves/Scale Curvature", "sel"),
    "StraightenCurves": ("Curves/Straighten", "sel"),
    # LockCurveLength: native in the shim since round 6 (cmds_r6c_ops.py)
    "UnlockCurveLength": ("Curves/Unlock Length", "sel"),
    # DetachComponent, ChamferVertex: native in the shim since round 6 (cmds_r6a_ops.py)
    "TransferShadingSets": ("Mesh/Transfer Shading Sets", "sel"),
    "SmoothProxy": ("Mesh/Smooth Proxy/Subdiv Proxy", "sel"),
    "DetachSkin": ("Skin/Unbind Skin", "sel"),
    "SmoothSkinWeights": ("Skin/Smooth Skin Weights", "here"),
    "RemoveUnusedInfluences": ("Skin/Edit Influences/Remove Unused Influences", "sel"),
    "CreateAreaLight": ("Create/Lights/Area Light", "menu"),
    "TemplateObject": ("Display/Object Display/Template", "here"),
    "UntemplateObject": ("Display/Object Display/Untemplate", "here"),
    "ToggleVisibilityAndKeepSelection": ("Display/Toggle Show/Hide", "sel"),
    "HideUnselectedObjects": ("Display/Hide/Hide Unselected Objects", "sel"),
    "HideAll": ("Display/Hide/All", "menu"),
    "NextFrame": ("Playback/Next Frame", "menu"),
    "PreviousFrame": ("Playback/Prev Frame", "menu"),
    "GoToMinFrame": ("Playback/Play Range Start", "menu"),
    "GoToMaxFrame": ("Playback/Play Range End", "menu"),
    "PlaybackRangeMinMax": ("Playback/Set Range to/Min/Max", "menu"),
}


def _b8_on(path, flagmap=None, ignore=(), objects=False, cmd=""):
    """A command the shim lacks, run as the menu item on its arguments: components are selected with the shim's
    select (edit mode), objects in the kit's pick order. Flags in ``flagmap`` become operator properties."""
    def fn(*args, **kw):
        opid, props = _menu_op(path)
        props.update(_map_flags(cmd, kw, flagmap or {}, ignore))
        names = list(_flatten(args))
        if names:
            if objects or not any("." in str(n) for n in names):
                _select_objects(names)
            else:
                _shim().select(names, replace=True)
        _call(opid, props)
        return None
    return fn


def polyUnsmooth(*args, **kw):
    """Mesh > Unsmooth (mesh.unsubdivide, the kit's menu item) on the whole mesh; -divisionLevels 1 only."""
    levels = int(_flags(kw, "divisionLevels", "dl", default=1))
    _map_flags("polyUnsmooth", kw, {}, ignore=("ch", "constructionHistory", "caching", "replaceOriginal", "rpo"))
    if levels != 1:
        raise TypeError("Invalid flag 'divisionLevels'")
    obs = _select_objects(list(_flatten(args)) or [o.name for o in _shim()._selection()])
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        bpy.ops.mesh.select_all(action='SELECT')
        opid, props = _menu_op("Mesh/Unsmooth")
        _call(opid, props)
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')
    return ["polyUnsmooth1"]


def _b8_joint_op(path):
    def fn(*args, **kw):
        if kw:
            raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
        _shim().select(list(_flatten(args)), replace=True)
        opid, props = _menu_op(path)
        _call(opid, props)
        return None
    return fn


def connectJoint(*args, **kw):
    """Skeleton > Connect Joint (allset.connect_joint): -connectMode / -parentMode, first joint picked first."""
    mode = 'PARENT' if _flags(kw, "parentMode", "pm") else 'CONNECT'
    _flags(kw, "connectMode", "cm")
    if kw:
        raise TypeError("Invalid flag '%s'" % sorted(kw)[0])
    _shim().select(list(_flatten(args)), replace=True)
    _call("allset.connect_joint", {"mode": mode})


ADAPTERS.update({"mel:" + k: (_b8_mel(p, how), "the kit's %s menu operator (runtime command %s)" % (p.replace("/", " > "), k))
                 for k, (p, how) in _B8_MEL.items()})
ADAPTERS.update({
    # polyAverageVertex, polySetToFaceNormal, polyAverageNormal: native in the shim since round 6 (cmds_r6a_ops.py)
    "polyUnsmooth": (polyUnsmooth, "mesh.unsubdivide in edit mode, all selected (Mesh > Unsmooth)"),
    "removeJoint": (_b8_joint_op("Skeleton/Remove Joints"), "allset.remove_joint (Skeleton > Remove Joints)"),
    # reroot / connectJoint: native in the shim since round 4 (command_line/cmds_rig_ops3.py)
    # fitBspline: native in the shim since round 6 (cmds_r6c_ops.py)
})


# polyDisc / polyGear / polyPrimitive / polySuperShape: native in the shim since round 4 (cmds_poly_ops5.py)


# --- batch 9 (scenarios 1100-1319): Display Hide / Show by type, Delete All by Type, editor menu items ---------------
# Appended by the batch-9 agent; the stand-ins above are untouched. Self-contained (only the helpers at the top of this
# file): each runs the kit's menu operator for the Maya runtime command / command (ui/menu_map.MAP, which includes
# the editor menus of ui/editor_menu_map), default options. Flags with no kit equivalent raise "Invalid flag".

def _b9_mel(path, how="menu"):
    """'menu': as is; 'sel': on the current object selection (kit pick order); 'here': current selection as it is."""
    def fn(text):
        if how == "sel":
            names = [o.name for o in _shim()._selection()]
            if names:
                _select_objects(names)
        opid, props = _menu_op(path)
        _call(opid, props)
    return fn


# polyMapDel, polyMergeUV, polyMapSew, polyContourProjection, polyForceUV and the SplitUV / CreateUVShellAlongBorder /
# DeleteUVs runtime commands are native in the shim (kit command_line/cmds_uv_ops2.py).
# SetRestPosition and the Skeleton > Joint Labelling runtime commands are native in the shim (kit
# command_line/cmds_rig_ops4.py; blender_child runs a bare runtime command the shim has).
_B9_MEL = {
    "HideSelectedObjects": ("Display/Hide/Hide Selection", "sel"),
    "HideAll": ("Display/Hide/All", "menu"),
    "ShowLastHidden": ("Display/Show/Show Last Hidden", "menu"),
    "BakeAllNonDefHistory": ("Edit/Delete All by Type/Non-Deformer History", "menu"),
    "DeleteAllShadingGroupsAndMaterials": ("Edit/Delete All by Type/Shading Groups and Materials", "menu"),
    "BakeCustomPivot": ("Modify/Bake Pivot", "sel"),
    "ReplaceObjects": ("Modify/Replace Objects", "sel"),
    # SnapPointToPoint: native in the shim since round 11a (cmds_r11a_ops.py)
    # ConformPolygon: native in the shim since round 6 (cmds_r6a_ops.py)
    "CutCurve": ("Curves/Cut", "sel"),
    "moveNurbsCurveSeam": ("Curves/Move Seam", "here"),
    "SetIKFKKeyframe": ("Key/IK/FK Keys/Set IK/FK Key", "here"),
    "MLdeleteUnused": ("Hypershade/Edit/Delete Unused Nodes", "menu"),
}
for _k, _t in (("Geometry", ("Hide Geometry/All", "Show Geometry/All")),
                        ("PolygonSurfaces", ("Hide Geometry/Polygon Surfaces", "Show Geometry/Polygon Surfaces")),
                        ("NURBSSurfaces", ("Hide Geometry/NURBS Surfaces", "Show Geometry/NURBS Surfaces")),
                        ("NURBSCurves", ("Hide Geometry/NURBS Curves", "Show Geometry/NURBS Curves")),
                        ("DeformingGeometry", ("Hide Geometry/Deforming Geometry", "Show Geometry/Deforming Geometry")),
                        ("Kinematics", ("Hide Kinematics/All", "Show Kinematics/All")),
                        ("Joints", ("Hide Kinematics/Joints", "Show Kinematics/Joints")),
                        ("IKHandles", ("Hide Kinematics/IK Handles", "Show Kinematics/IK Handles")),
                        ("Deformers", ("Hide Deformers/All", "Show Deformers/All")),
                        ("Lattices", ("Hide Deformers/Lattices", "Show Deformers/Lattices")),
                        ("Clusters", ("Hide Deformers/Clusters", "Show Deformers/Clusters")),
                        ("Nonlinears", ("Hide Deformers/Nonlinears", "Show Deformers/Nonlinears")),
                        ("Lights", ("Lights", "Lights")), ("Cameras", ("Cameras", "Cameras"))):
    _B9_MEL["Hide" + _k] = ("Display/Hide/" + _t[0], "menu")
    _B9_MEL["Show" + _k] = ("Display/Show/" + _t[1], "menu")
del _k, _t


def _b9_sel_op(path, ignore=(), flagmap=None, cmd=""):
    """A command the shim lacks, run as the menu item on its object arguments (kit pick order)."""
    def fn(*args, **kw):
        opid, props = _menu_op(path)
        props.update(_map_flags(cmd, kw, flagmap or {}, ignore))
        names = list(_flatten(args))
        if names:
            if any("." in str(n) for n in names):
                _shim().select(names, replace=True)
            else:
                _select_objects(names)
        _call(opid, props)
        return [o.name for o in bpy.context.selected_objects]
    return fn


def imagePlane(*args, **kw):
    """Create > Free Image Plane (allset.create IMAGE_PLANE, default options): [transform, shape]."""
    if args or kw:
        raise TypeError("Invalid flag '%s'" % (sorted(kw)[0] if kw else "camera"))
    opid, props = _menu_op("Create/Free Image Plane")
    _call(opid, props)
    ob = bpy.context.view_layer.objects.active
    try:
        shape = _shim().shape_name_for(ob.name)
    except Exception:
        shape = ob.name + "Shape"
    return [ob.name, shape]


# polyClipboard: native in the shim since round 6 (cmds_r6a_ops.py)


# alignCurve: native in the shim since round 6 (cmds_r6c_ops.py)


ADAPTERS.update({"mel:" + k: (_b9_mel(p, how), "the kit's %s menu operator (runtime command %s)" % (p.replace("/", " > "), k))
                 for k, (p, how) in _B9_MEL.items() if "mel:" + k not in ADAPTERS})
ADAPTERS.update({
    "imagePlane": (imagePlane, "allset.create IMAGE_PLANE (Create > Free Image Plane)"),
    # polyClipboard: native in the shim since round 6 (cmds_r6a_ops.py)
})


# --- batch 10 (scenarios 1400-1553): editor menu bars (UV Editor, Graph Editor, Shape Editor, Trax), main-menu items -
# Appended by the batch-10 agent; the stand-ins above are untouched. Self-contained (only the helpers at the top of
# this file): each runs the kit's menu operator for the Maya runtime command / MEL procedure (ui/menu_map.MAP, editor
# menus included), default options. Flags with no kit equivalent raise "Invalid flag".

def _b10_mel(path, how="here"):
    """'menu': as is; 'sel': on the current object selection (kit pick order); 'here': current selection as it is;
    ('prop', value): set the menu item's check property."""
    def fn(text):
        if isinstance(how, tuple) and how[0] == "prop":
            item = import_module(MODULE + ".ui.menu_map").MAP[path]
            owner, attr = item[1].rsplit(".", 1)
            obj = bpy.context
            for part in owner.split("."):
                obj = getattr(obj, part)
            setattr(obj, attr, how[1])
            return
        if how == "sel":
            names = [o.name for o in _shim()._selection()]
            if names:
                _select_objects(names)
        if how == "uvedit" and bpy.context.mode == 'OBJECT':     # the UV Editor shows the selected meshes' UVs
            bpy.ops.object.mode_set(mode='EDIT')
        opid, props = _menu_op(path)
        _call(opid, props)
    return fn


_UVE = "UV Editor/"
_B10_MEL = {
    "texOrientEdge": (_UVE + "Modify/Orient Shells to Edges", "here"),
    "DistributeShells": (_UVE + "Modify/Distribute Shells", "here"),
    "UVUnstackShells": (_UVE + "Modify/Unstack Shells", "here"),
    "texGatherShells": (_UVE + "Modify/Gather Shells", "here"),
    "UVStackSimilarShells": (_UVE + "Modify/Stack Similar Shells", "here"),
    "texLinearAlignUVs": (_UVE + "Modify/Linear Align", "here"),
    "AlignUV": (_UVE + "Modify/Align", "here"),
    "MatchUVs": (_UVE + "Modify/Match UVs", "here"),
    "MapUVBorder": (_UVE + "Modify/Map Border", "here"),
    "texStraightenShell": (_UVE + "Modify/Straighten Shell", "here"),
    "LayoutUVAlong": (_UVE + "Modify/Layout Along", "here"),
    "UVStraighten": (_UVE + "Modify/Straighten UVs", "here"),
    "DistributeUVs": (_UVE + "Modify/Distribute UVs", "here"),
    "polyRotateUVsByVertex": (_UVE + "Modify/Cycle", "here"),
    "StitchTogether": (_UVE + "Cut/Sew/Stitch Together", "here"),
    "GridUV": (_UVE + "Cut/Sew/Create Shell (Grid)", "here"),
    "UVNormalBasedProjection": (_UVE + "Create/Normal-based", "here"),
    "DeleteUVs": (_UVE + "Edit/Delete", "here"),
    "CopyUVs": (_UVE + "Edit/Copy", "here"),
    "PasteUVs": (_UVE + "Edit/Paste", "here"),
    "SelectUnmappedFaces": (_UVE + "Select/Unmapped Faces", "uvedit"),
    "SelectUVBorderComponents": (_UVE + "Select/Texture Borders", "here"),
    "CreateBlendShape": ("Shape Editor/Create/Blend Shape Deformer", "sel"),
    "AddTargetShape": ("Shape Editor/Create/Add Target", "sel"),
    "KeyBlendShapeTargetsWeight": ("Key/Set Blend Shape Target Weight Keys", "sel"),
    "CopySelected": ("Edit/Copy", "sel"),
    "CutSelected": ("Edit/Cut", "sel"),
    "PasteSelected": ("Edit/Paste", "menu"),
    "LODGenerateMeshes": ("Edit/LOD (Level of Detail)/Generate LOD Meshes", "sel"),
    "CreateSweepMesh": ("Create/Sweep Mesh", "sel"),
    "SelectAllImagePlanes": ("Select/All by Type/Image Planes", "menu"),
    "DisableIKSolvers": ("Modify/Evaluate Nodes/IK Solvers", ("prop", False)),
    "EnableIKSolvers": ("Modify/Evaluate Nodes/IK Solvers", ("prop", True)),
    "DisableAll": ("Modify/Evaluate Nodes/Ignore All", "menu"),
    "EnableAll": ("Modify/Evaluate Nodes/Evaluate All", "menu"),
    "PolygonCopy": ("Mesh/Clipboard Actions/Copy Attributes", "sel"),
    "PolygonPaste": ("Mesh/Clipboard Actions/Paste Attributes", "sel"),
    "PolygonClearClipboard": ("Mesh/Clipboard Actions/Clear Clipboard", "menu"),
    "PolySmartBevel": ("Edit Mesh/Smart Bevel", "here"),
    "SmartExtrude": ("Edit Mesh/Smart Extrude", "here"),
    "SetKeyframeForVertexColor": ("Mesh Display/Set Keyframe for Vertex Color", "here"),
    # CreateTextureDeformer, Solidify: native in the shim since round 6 (cmds_r6a_ops.py)
    "CopyVertexWeights": ("Skin/Copy Vertex Weights", "here"),
    "PasteVertexWeights": ("Skin/Paste Vertex Weights", "here"),
    "WeightHammer": ("Skin/Hammer Skin Weights", "here"),
    "SubstituteGeometry": ("Skin/Substitute Geometry", "sel"),
    "GoToNextDrivenKey": ("Key/Set Driven Key/Go to Next", "sel"),
    "GoToPreviousDrivenKey": ("Key/Set Driven Key/Go to Previous", "sel"),
    "MoveIKtoFK": ("Key/IK/FK Keys/Move IK to FK", "sel"),
    "MergeCharacterSet": ("Key/Merge Character Sets", "here"),
    "DeleteAllClips": ("Edit/Delete All by Type/Clips", "menu"),
}


def polyCopyUV(*args, **kw):
    """UV Editor > UV Sets > Copy UVs to UV Set > map1 (allset.uv_set_copy_to): the current UV set into map1."""
    src = _flags(kw, "uvSetNameInput", "uvi")
    dst = _flags(kw, "uvSetName", "uvs")
    _flags(kw, "constructionHistory", "ch")
    if kw or dst != "map1":
        raise TypeError("Invalid flag '%s'" % (sorted(kw)[0] if kw else "uvSetName"))
    names = sorted({str(n).split(".")[0] for n in _flatten(args)})
    _select_objects(names)
    ob = bpy.context.view_layer.objects.active
    if src and ob.data.uv_layers.active and ob.data.uv_layers.active.name != src:
        raise TypeError("Invalid flag 'uvSetNameInput'")
    bpy.ops.object.mode_set(mode='EDIT')         # the UV Editor's menu: the selected meshes in edit mode
    opid, props = _menu_op(_UVE + "UV Sets/Copy UVs to UV Set/map1")
    _call(opid, props)


ADAPTERS.update({"mel:" + k: (_b10_mel(p, how), "the kit's %s menu operator (runtime command %s)" % (p.replace("/", " > "), k))
                 for k, (p, how) in _B10_MEL.items() if "mel:" + k not in ADAPTERS})
ADAPTERS.update({k: v for k, v in {
    "polyCopyUV": (polyCopyUV, "allset.uv_set_copy_to (UV Editor > UV Sets > Copy UVs to UV Set > map1)"),
}.items() if k not in ADAPTERS})


def _r9dyn_create_ncloth(text):
    """``createNCloth 0`` (a MEL procedure with an argument): the shim's createNCloth (cmds_dyn_ops.py)."""
    words = text.strip().rstrip(";").split()
    return _shim().createNCloth(*[int(w) for w in words[1:]])


ADAPTERS.update({k: v for k, v in {
    "mel:createNCloth": (_r9dyn_create_ncloth, "the shim's createNCloth with the MEL argument (nCloth > Create nCloth)"),
}.items() if k not in ADAPTERS})
