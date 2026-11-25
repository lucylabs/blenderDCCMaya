# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 14c (parity scenarios 2456-2568; values from Maya 2027.3):

- Select > Components > Vertex Face / Control Vertex / Curve Point / Hull / Surface Point (SelectVertexFaceMask,
  SelectCVsMask, SelectCurvePointsMask, SelectHullsMask, SelectSurfacePointsMask): component mode on the selection
  and Maya's pick mask (``selectType -q -polymeshVtxFace / -controlVertex / -hull / -curveParameterPoint /
  -surfaceParameterPoint``; session only). Blender has no vertex-face, hull or parameter-point picking: the masks
  are kept for scripts, the Edit mode pick stays Blender's.
- Playback > Play / Backward / Stop (PlaybackForward, PlaybackBackward, PlaybackStop) and ``play -state / -forward``
  (``-q``): Blender's animation playback in a window; without one (a background run) the state is kept only.
- Visualize > Time Slider Bookmarks > Delete (DeleteCurrentBookmark): the selected bookmarks go (none selected:
  nothing, parity 2526).
- Hypershade > Edit > Delete with a material / texture / utility selected (``delete`` with no names: the selected
  nodes), Delete All by Type > Utilities / Bake Sets, Select All by Type > Utilities / Bake Sets, Delete Duplicate
  Shading Networks (materials of one type with the same values and no inputs: the later ones go, their shading
  groups' members join the first one's group); Mesh Display > Assign New Set (AssignNewSet: a ``vertexBakeSetN``
  data node holding the selected meshes' shapes; ``ls -type bakeSet / vertexBakeSet``, ``sets -q``).
- Hypershade > Create > Image Plane (``shadingNode imagePlane -asUtility``: a free image plane, its shape returned
  and selected like Maya's).
- File > Archive Scene (ArchiveScene): ``<scene file>.zip`` next to the saved scene, holding the scene file and the
  project's workspace.mel.
- Toon > Reverse Surfaces: the reversed faces' normals are their face normals (Maya's reversed sphere draws flat).
- UV > Camera-based (UVCameraBasedProjection), Visualize > Update Snapshot, ``cluster`` / ``ls`` on curve CVs
  (Select > Cluster Curve), Deform > ShrinkWrap (Create, Set / Remove Target, Set / Remove Inner Object, Add / Remove
  Surfaces; ``listConnections`` of targetGeom / innerGeom), Modify > Convert > Fluid to Polygons, and ``setAttr`` of a
  startup camera transform in a scene emptied of them (the four cameras come back, as a new Maya scene has them).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import os
import zipfile

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["ReverseToonObjects", "selectType", "SelectVertexMask", "SelectEdgeMask", "SelectFacetMask", "SelectMultiComponentMask",
            "SelectUVMask", "SelectMeshUVShell", "delete", "ls", "sets", "shadingNode", "cluster",
            "listConnections", "attributeQuery", "setAttr"]
_RUNTIME = ["SelectVertexFaceMask", "SelectCVsMask", "SelectCurvePointsMask", "SelectHullsMask",
            "SelectSurfacePointsMask", "PlaybackForward", "PlaybackBackward", "PlaybackStop",
            "DeleteCurrentBookmark", "HypershadeDeleteAllUtilities", "HypershadeSelectUtilities",
            "HypershadeDeleteAllBakeSets", "HypershadeSelectBakeSets", "HypershadeDeleteDuplicateShadingNetworks",
            "AssignNewSet", "ArchiveScene", "UVCameraBasedProjection", "UpdateSnapshot", "CreateShrinkWrap",
            "SetShrinkWrapTarget", "RemoveShrinkWrapTarget", "SetShrinkWrapInnerObject",
            "RemoveShrinkWrapInnerObject", "AddShrinkWrapSurfaces", "RemoveShrinkWrapSurfaces", "FluidsToPolygons"]
__all__ = _WRAPPED + _RUNTIME + ["play"]
MEL_PROCS = ()

_BASE = {}
BAKE_TYPES = ("vertexBakeSet", "textureBakeSet")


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


# --- Select > Components masks ----------------------------------------------------------------------------------------

# Maya's pick mask of the components the kit's Edit mode has no picking for (Maya's startup state)
_MASK = {"polymeshVtxFace": False, "controlVertex": True, "hull": False, "curveParameterPoint": False,
         "surfaceParameterPoint": False}
_MASK_FLAGS = (("polymeshVtxFace", "pvf"), ("controlVertex", "cv"), ("hull", "hl"),
               ("curveParameterPoint", "cpp"), ("surfaceParameterPoint", "spp"))
_POLY_FLAGS = ("polymeshVertex", "pv", "polymeshEdge", "pe", "polymeshFace", "pf", "polymeshUV", "puv",
               "meshUVShell", "msh", "meshComponents", "mc")


def selectType(*args, **kwargs):
    """``selectType``; also -polymeshVtxFace / -controlVertex / -hull / -curveParameterPoint /
    -surfaceParameterPoint (kept for scripts); with Vertex Face on, -q -polymeshVertex is off like Maya's."""
    kw = dict(kwargs)
    mine = {}
    for long, short in _MASK_FLAGS:
        for key in (long, short):
            if key in kw:
                mine[long] = kw.pop(key)
    query = kw.get("query", kw.get("q", False))
    if mine:
        rest = set(kw) - {"query", "q"}
        if rest:
            raise RuntimeError("selectType: give the NURBS / vertex face masks on their own")
        if list(_flatten(args)):
            raise TypeError("selectType takes no objects")
        if query:
            if len(mine) != 1:
                raise RuntimeError("selectType: query one mask flag")
            return bool(_MASK[next(iter(mine))])
        for name, on in mine.items():
            _MASK[name] = bool(on)
        return None
    if query and _MASK["polymeshVtxFace"] and (kw.get("polymeshVertex") or kw.get("pv")):
        return False
    if not query and any(k in kw for k in _POLY_FLAGS):
        _MASK["polymeshVtxFace"] = False
    return _BASE["selectType"](*args, **kwargs)


def _plain_mask(name):
    def fn(*args, **kwargs):
        _MASK["polymeshVtxFace"] = False
        return _BASE[name](*args, **kwargs)
    fn.__name__ = name
    fn.__doc__ = f"``{name}`` (Select > Components); the vertex face mask goes off."
    return fn


for _name in ("SelectVertexMask", "SelectEdgeMask", "SelectFacetMask", "SelectMultiComponentMask", "SelectUVMask",
              "SelectMeshUVShell"):
    globals()[_name] = _plain_mask(_name)
del _name


def _component_mode():
    """Component (Edit) mode on the lead selected object, any type Blender can edit."""
    vl = bpy.context.view_layer
    sel = _shim._selection()
    if not sel:
        return
    if vl.objects.active is None or vl.objects.active not in sel:
        vl.objects.active = sel[-1]
    ob = vl.objects.active
    if ob.mode != 'EDIT' and ob.visible_get() and ob.type in ('MESH', 'CURVE', 'SURFACE', 'LATTICE'):
        bpy.ops.object.mode_set(mode='EDIT')
        if ob.type in ('CURVE', 'SURFACE'):       # Maya: no CVs picked yet (Blender keeps the points' old pick)
            bpy.ops.curve.select_all(action='DESELECT')
        elif ob.type == 'LATTICE':
            bpy.ops.lattice.select_all(action='DESELECT')


def _mask_command(cmd, on, off=()):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        for name in on:
            _MASK[name] = True
        for name in off:
            _MASK[name] = False
        _component_mode()
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"Select > Components ({cmd}): component mode, Maya's {' / '.join(on)} pick mask."
    return fn


_NURBS = ("controlVertex", "hull", "curveParameterPoint", "surfaceParameterPoint")
SelectVertexFaceMask = _mask_command("SelectVertexFaceMask", ("polymeshVtxFace",))
SelectCVsMask = _mask_command("SelectCVsMask", ("controlVertex",), ("hull", "curveParameterPoint",
                                                                   "surfaceParameterPoint", "polymeshVtxFace"))
SelectCurvePointsMask = _mask_command("SelectCurvePointsMask", ("curveParameterPoint", "surfaceParameterPoint"),
                                      ("controlVertex", "hull"))
SelectHullsMask = _mask_command("SelectHullsMask", ("hull",), ("controlVertex", "curveParameterPoint",
                                                              "surfaceParameterPoint"))
SelectSurfacePointsMask = _mask_command("SelectSurfacePointsMask", ("surfaceParameterPoint",),
                                        ("controlVertex", "hull", "curveParameterPoint"))


# --- Playback ---------------------------------------------------------------------------------------------------------

_PLAY = {"state": False, "forward": True}


def _play_window():
    wm = bpy.context.window_manager
    if bpy.app.background or wm is None:
        return None
    return next((w for w in wm.windows if w.screen is not None), None)


def _playing():
    w = _play_window()
    if w is not None:
        return bool(w.screen.is_animation_playing)
    return _PLAY["state"]


def _set_play(state, forward=None):
    if forward is not None:
        _PLAY["forward"] = bool(forward)
    w = _play_window()
    if w is not None:
        with bpy.context.temp_override(window=w, screen=w.screen):
            if w.screen.is_animation_playing:
                bpy.ops.screen.animation_cancel(restore_frame=False)
            if state:
                bpy.ops.screen.animation_play(reverse=not _PLAY["forward"])
    _PLAY["state"] = bool(state)


def play(*args, **kwargs):
    """``play`` = the Time Slider's play buttons: ``-state on/off`` with ``-forward``; ``-q -state`` (playing?),
    ``-q -forward`` (playing forward?)."""
    f = _Flags("play", kwargs)
    query = f.get("query", "q", False)
    state = f.get("state", "st")
    forward = f.get("forward", "fwd")
    f.get("wait", "w", False)
    f.get("playSound", "ps", False)
    f.get("sound", "s")
    f.get("record", "rec", False)
    f.done()
    if list(_flatten(args)):
        raise TypeError("play takes no objects")
    if query:
        if state is not None:
            return _playing()
        if forward is not None:
            return _playing() and _PLAY["forward"]
        raise RuntimeError("play -q: give -state or -forward")
    _set_play(True if state is None else bool(state), True if forward is None else bool(forward))
    return None


def PlaybackForward(*args, **kwargs):
    """Playback > Play (Alt+V)."""
    _runtime("PlaybackForward", args, kwargs)
    _set_play(True, True)
    return None


def PlaybackBackward(*args, **kwargs):
    """Playback > Play Backward."""
    _runtime("PlaybackBackward", args, kwargs)
    _set_play(True, False)
    return None


def PlaybackStop(*args, **kwargs):
    """Playback > Stop."""
    _runtime("PlaybackStop", args, kwargs)
    _set_play(False)
    return None


# --- bookmarks --------------------------------------------------------------------------------------------------------

def DeleteCurrentBookmark(*args, **kwargs):
    """Visualize > Time Slider Bookmarks > Delete Bookmark: the selected bookmarks go."""
    _runtime("DeleteCurrentBookmark", args, kwargs)
    from . import cmds_cov13_ops
    picked = set(_sel_names())
    names = [b[0] for b in cmds_cov13_ops.bookmarks() if b[0] in picked]
    if names:
        _shim.delete(names)
    return None


# --- Hypershade -------------------------------------------------------------------------------------------------------

def _sel_names():
    return [str(n) for n in (_shim.ls(selection=True) or [])]


def delete(*args, **kwargs):
    """``delete``; with no names and no object selected: the selected non-DAG nodes (Hypershade > Edit > Delete of
    a material, texture or utility)."""
    if not list(_flatten(args)) and not kwargs and not _shim._selection():
        from . import cmds_nodes
        nodes = cmds_nodes.extra_selection()
        if nodes:
            delete(nodes)
            _shim.select(clear=True)
            return None
    names = [str(n) for n in _flatten(args)]
    mats = [bpy.data.materials.get(n) for n in names if bpy.data.objects.get(n) is None]
    mats = [m for m in mats if m is not None and not m.is_grease_pencil]
    if mats and not kwargs:
        # a material by name: it goes, its surfaces go back to initialShadingGroup
        from ..operators import material
        from . import cmds_hypershade_ops
        fixed = [m.name for m in mats if m.get(material.DEFAULT_PROP)]
        if fixed:
            raise RuntimeError(f"Non-deletable node '{fixed[0]}' cannot be deleted.")
        gone = {m.name for m in mats}
        cmds_hypershade_ops._remove_materials(mats)
        cmds_hypershade_ops._drop_from_selection(gone)
        rest = [n for n in names if n not in gone]
        return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)


def _utilities():
    from . import cmds_shading_nodes as sn
    out = []
    for g in sn.all_nodes():
        entry = sn.list_entry(g)
        if entry is not None and entry[0] == sn.UTILITY:
            out.append(g.name)
    return sorted(out)


def HypershadeDeleteAllUtilities(*args, **kwargs):
    """Hypershade > Edit > Delete All by Type > Utilities."""
    _runtime("HypershadeDeleteAllUtilities", args, kwargs)
    names = _utilities()
    if names:
        _shim.delete(names)
    return None


def _select_nodes(names):
    from . import cmds_nodes
    if names:
        cmds_nodes.select_nodes(names)
    else:
        _shim.select(clear=True)


def HypershadeSelectUtilities(*args, **kwargs):
    """Hypershade > Edit > Select All by Type > Utilities."""
    _runtime("HypershadeSelectUtilities", args, kwargs)
    _select_nodes(_utilities())
    return None


def _bake_sets(types=BAKE_TYPES):
    return sorted(n for n, d in _r11b()._nodes().items() if d.get("type") in types)


def AssignNewSet(*args, **kwargs):
    """Mesh Display > Assign New Set (a vertex bake set): ``vertexBakeSetN`` holding the selected meshes' shapes;
    the selection stays."""
    _runtime("AssignNewSet", args, kwargs)
    shapes = [_shim.shape_of(o) for o in _shim._selection() if o.type == 'MESH']
    if not shapes:
        raise RuntimeError("AssignNewSet: select polygon objects")
    return _r11b()._new_data_node("vertexBakeSet", members=shapes)


def HypershadeDeleteAllBakeSets(*args, **kwargs):
    """Hypershade > Edit > Delete All by Type > Bake Sets."""
    _runtime("HypershadeDeleteAllBakeSets", args, kwargs)
    names = _bake_sets()
    if names:
        _shim.delete(names)
    return None


def HypershadeSelectBakeSets(*args, **kwargs):
    """Hypershade > Edit > Select All by Type > Bake Sets."""
    _runtime("HypershadeSelectBakeSets", args, kwargs)
    _select_nodes(_bake_sets())
    return None


def ls(*args, **kwargs):
    """``ls``; also ``-type bakeSet / vertexBakeSet / textureBakeSet`` (Assign New Set's data nodes); ``ls -sl`` in
    component mode on curves / surfaces / lattices with no point picked: nothing (Maya hilites those objects, they
    aren't selected)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    plain = not list(_flatten(args))
    cvs = _cv_names(args, kwargs)
    if cvs is not None:
        return cvs
    if isinstance(typ, str) and plain and set(kwargs) <= {"type", "typ"}:
        if typ == "bakeSet":
            return _bake_sets()
        if typ in BAKE_TYPES:
            return _bake_sets((typ,))
    res = _BASE["ls"](*args, **kwargs)
    if plain and res and set(kwargs) <= {"selection", "sl", "long", "l"} and \
            bpy.context.mode in ('EDIT_CURVE', 'EDIT_SURFACE', 'EDIT_LATTICE'):
        editing = {o.name for o in bpy.context.objects_in_mode}
        if all(str(n).rsplit("|", 1)[-1] in editing for n in res):
            return []
    return res


def _cv_names(args, kwargs):
    """``ls <curve>.cv[*]`` (``-flatten``): the curves' / surfaces' CV names like Maya's (a curve's unflattened:
    ``crv.cv[0:3]``); None when the names aren't all CVs of curves / surfaces."""
    names = list(_flatten(args))
    if not names or not set(kwargs) <= {"flatten", "fl"}:
        return None
    from . import cmds_curve_ops
    found = cmds_curve_ops._cv_targets(names)
    if not found:
        return None
    flat = bool(kwargs.get("flatten", kwargs.get("fl", False)))
    out = []
    for ob, ids in found:
        if ob.type == 'CURVE':
            idx = sorted({i for i, _j in ids})
            if flat:
                out += [f"{ob.name}.cv[{i}]" for i in idx]
            else:
                runs, start = [], None
                for k, i in enumerate(idx):
                    if start is None:
                        start = i
                    if k + 1 == len(idx) or idx[k + 1] != i + 1:
                        runs.append((start, i))
                        start = None
                out += [f"{ob.name}.cv[{a}]" if a == b else f"{ob.name}.cv[{a}:{b}]" for a, b in runs]
        elif flat:
            out += [f"{ob.name}.cv[{i}][{j}]" for i, j in sorted(set(ids))]
        else:
            return None
    return [n for k, n in enumerate(out) if n not in out[:k]]


def sets(*args, **kwargs):
    """``sets``; also ``sets -q <bake set>`` (its members)."""
    names = [str(a) for a in _flatten(args)]
    if len(names) == 1 and set(kwargs) <= {"query", "q"} and (kwargs.get("query") or kwargs.get("q")):
        d = _r11b()._node(names[0])
        if d is not None and d.get("type") in BAKE_TYPES:
            return list(d.get("members") or []) or None
    return _BASE["sets"](*args, **kwargs)


def _material_signature(mat):
    """(type, values) of a material with no inputs, or None (a network with inputs is never a duplicate here)."""
    from . import cmds_material_ops as mo
    if mo._table(mat) is None:
        return None
    from . import cmds_shading_nodes as sn
    if mat.get(sn.IN_PROP):
        return None
    names = mo.attr_names(mat) or []
    values = []
    for a in names:
        v = mo.value(mat, a)
        if v is mo.MISSING or v is mo.UNREADABLE:
            continue
        values.append((a, repr(v)))
    return mo._type(mat), tuple(values)


def HypershadeDeleteDuplicateShadingNetworks(*args, **kwargs):
    """Hypershade > Edit > Delete Duplicate Shading Networks: materials of one type with the same values and no
    inputs are one network; the later ones go and their surfaces move to the first one's shading group."""
    _runtime("HypershadeDeleteDuplicateShadingNetworks", args, kwargs)
    from . import cmds_material_ops as mo
    from ..operators import material
    mats = [m for m in bpy.data.materials if mo._table(m) is not None and not material.is_default(m)
            and any(any(s.material is m for s in getattr(o, "material_slots", ())) for o in bpy.context.scene.objects)]
    first = {}
    dupes = []
    for m in sorted(mats, key=lambda m: m.name):
        sig = _material_signature(m)
        if sig is None:
            continue
        if sig in first:
            dupes.append((m, first[sig]))
        else:
            first[sig] = m
    from ..operators import material
    for m, keep in dupes:
        users = [o.name for o in bpy.context.scene.objects
                 if any(s.material is m for s in getattr(o, "material_slots", ()))]
        if users:
            _shim.sets(users, edit=True, forceElement=material.shading_group_name(keep))
        delete(m.name)
    return None


def shadingNode(*args, **kwargs):
    """``shadingNode``; also ``imagePlane -asUtility`` (Hypershade > Create > Image Plane: a free image plane, its
    shape returned and selected)."""
    types = [str(t) for t in _flatten(args)]
    if types == ["imagePlane"]:
        f = _Flags("shadingNode", kwargs)
        name = f.get("name", "n")
        for long, short in (("asUtility", "au"), ("asShader", "asShader"), ("asTexture", "at"),
                            ("asRendering", "ar"), ("asLight", "al"), ("asPostProcess", "app"),
                            ("skipSelect", "ss"), ("shared", "s")):
            f.get(long, short, False)
        f.done()
        made = _shim.imagePlane(name=name) if name else _shim.imagePlane()
        ob = _shim._object(made[0])
        from . import cmds_select_ops
        cmds_select_ops._remember([ob], shape_only=[ob])
        return made[1]
    return _BASE["shadingNode"](*args, **kwargs)


# --- File > Archive Scene ---------------------------------------------------------------------------------------------

def ArchiveScene(*args, **kwargs):
    """File > Archive Scene: ``<scene file>.zip`` next to the saved scene with the scene file and the project's
    workspace.mel (Maya's archive of the scene's files)."""
    _runtime("ArchiveScene", args, kwargs)
    path = _shim.file(query=True, sceneName=True)
    if not path or not os.path.isfile(path):
        raise RuntimeError("ArchiveScene: save the scene first")
    from . import cmds_cov13_ops as c13
    root = c13._ws_root()
    ws = c13._ws_file(root)
    zpath = path + ".zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(path, os.path.basename(path))
        if os.path.isfile(ws):
            z.write(ws, "workspace.mel")
        else:
            lines = ["//Maya 2027 Project Definition", ""]
            lines += [f'workspace -fr "{k}" "{v}";' for k, v in sorted(c13._WS["rules"].items())]
            z.writestr("workspace.mel", "\n".join(lines) + "\n")
    return None


# --- UV > Camera-based ----------------------------------------------------------------------------------------------

def _view_matrix(context):
    """World -> view matrix of the current camera and whether it is a perspective one: the 3D View's (a camera view:
    that camera), else Maya's persp."""
    screen = None if bpy.app.background else getattr(context, "screen", None)
    for area in (screen.areas if screen is not None else ()):
        if area.type == 'VIEW_3D':
            r3d = area.spaces.active.region_3d
            if r3d is not None:
                return r3d.view_matrix.copy(), bool(r3d.is_perspective)
    from ..operators import startup_cameras, units
    cam = next((o for o in startup_cameras.cameras(bpy.context.scene) if o.name == "persp"), None)
    if cam is None:     # a scene without the startup cameras: Maya's new-scene persp
        return startup_cameras.maya_matrix("persp", units.maya_unit(bpy.context.scene)).inverted(), True
    persp = cam.type != 'CAMERA' or cam.data.type != 'ORTHO'
    return cam.matrix_world.inverted(), persp


def UVCameraBasedProjection(*args, **kwargs):
    """UV > Camera-based: the selected faces projected through the current camera (perspective: divided by depth;
    u, v = the view's right and up), scaled uniformly so the larger side spans 0-1 from the lower-left corner (Maya
    2027.3 GUI, 2489); polyPlanarProj in the history like Maya's."""
    _runtime("UVCameraBasedProjection", args, kwargs)
    import bmesh
    from . import cmds_uv_ops3 as uv3
    from .cmds_poly_ops2 import finish, inputs
    context = bpy.context
    obs = uv3._edit_meshes()
    if not obs:
        raise RuntimeError("UVCameraBasedProjection: select faces of a mesh")
    view, persp = _view_matrix(context)
    out = []
    for ob in obs:
        before = inputs(ob)
        bm = bmesh.from_edit_mesh(ob.data)
        layer = bm.loops.layers.uv.active or bm.loops.layers.uv.new("map1")
        faces = [f for f in bm.faces if f.select]
        if not faces:
            continue
        m = view @ ob.matrix_world
        pts = {}
        for f in faces:
            for v in f.verts:
                c = m @ v.co
                pts[v] = (c.x / -c.z, c.y / -c.z) if persp and abs(c.z) > 1e-12 else (c.x, c.y)
        lo = [min(p[i] for p in pts.values()) for i in (0, 1)]
        span = max(max(p[i] for p in pts.values()) - lo[i] for i in (0, 1)) or 1.0
        for f in faces:
            for loop in f.loops:
                p = pts[loop.vert]
                loop[layer].uv = ((p[0] - lo[0]) / span, (p[1] - lo[1]) / span)
        bmesh.update_edit_mesh(ob.data)
        made = finish(context, ob, before, "polyPlanarProj")
        if made is not None:
            out.append(made)
    return out or None


# --- Toon > Reverse Surfaces ----------------------------------------------------------------------------------------

def ReverseToonObjects(*args, **kwargs):
    """Toon > Reverse Surfaces; the reversed meshes' edges are hard (Maya's reversed sphere has its face normals,
    parity 2463)."""
    import bmesh
    meshes = [o for o in _shim._selection() if o.type == 'MESH']
    out = _BASE["ReverseToonObjects"](*args, **kwargs)
    for ob in meshes:
        if ob.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(ob.data)
            for e in bm.edges:
                e.smooth = False
            bmesh.update_edit_mesh(ob.data)
        else:
            for e in ob.data.edges:
                e.use_edge_sharp = True
    return out


# --- cluster on curve CVs (Select > Cluster Curve) --------------------------------------------------------------------

def cluster(*args, **kwargs):
    """``cluster``; also on a NURBS curve's CVs (``crv.cv[2]``: Deform > Cluster in component mode, the kit's
    Cluster on those control points); returns [clusterN, clusterNHandle] and selects the handle."""
    names = list(_flatten(args))
    if not names or not set(kwargs) <= {"envelope", "en"}:
        return _BASE["cluster"](*args, **kwargs)
    from . import cmds_curve_ops
    found = cmds_curve_ops._cv_targets(names)
    if not found or len(found) != 1 or found[0][0].type != 'CURVE' or \
            any(sp.type == 'BEZIER' for sp in found[0][0].data.splines):
        return _BASE["cluster"](*args, **kwargs)
    ob, ids = found[0]
    env = float(kwargs.get("envelope", kwargs.get("en", 1.0)))
    context = bpy.context
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    points = [p for sp in ob.data.splines for p in sp.points]
    want = {i for i, _j in ids}
    for i, p in enumerate(points):
        p.select = i in want
    _shim._select_only([ob])
    before = {md.name for md in ob.modifiers}
    bpy.ops.object.mode_set(mode='EDIT')
    r = bpy.ops.allset.cluster(envelope=env)
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    if r != {'FINISHED'}:
        raise RuntimeError("cluster: the kit's Cluster did not run")
    md = next(m for m in ob.modifiers if m.name not in before)
    handle = md.object
    # Maya: the handle's translate is 0, its pivot at the points' centre (the kit's pivot offset = delta_location)
    handle.delta_location = handle.location.copy()
    handle.location = (0.0, 0.0, 0.0)
    _shim.new_rotation_mode(handle)
    _shim._select_only([handle])
    return [md.name, handle.name]


# --- Visualize > Update Snapshot ------------------------------------------------------------------------------------

def UpdateSnapshot(*args, **kwargs):
    """Visualize > Update Snapshot: the snapshots of the selection (a group, a copy or the source) sampled again."""
    _runtime("UpdateSnapshot", args, kwargs)
    from ..operators import anim_snapshot
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    groups = anim_snapshot.groups_for(_shim._selection())
    if not groups:
        print(f"# Warning: {anim_snapshot.NOTHING_TO_UPDATE}")
        return None
    for grp in groups:
        anim_snapshot.rebuild(bpy.context, grp)
    _shim._view_layer()
    return None


# --- Deform > ShrinkWrap ----------------------------------------------------------------------------------------------

def _wraps(ob):
    from ..operators import maya_deform_nodes as mdn
    return [md for md in getattr(ob, "modifiers", ()) if mdn.kind_of(md) == "shrinkWrap"]


def _wrap_pick(cmd):
    """(the wrapped objects' shrinkWraps, the object selected last) of a ShrinkWrap edit's selection."""
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    sel = _shim._selection()
    if len(sel) < 2 or sel[-1].type != 'MESH':
        raise RuntimeError(f"{cmd}: select the wrapped object, then a mesh")
    mds = [md for ob in sel[:-1] for md in _wraps(ob)]
    if not mds:
        raise RuntimeError(f"{cmd}: no shrinkWrap on the selected objects")
    return mds, sel[-1]


def _members(name):
    """The objects one shrinkWrap node (modifiers of that name) deforms."""
    return [o for o in bpy.context.scene.objects if any(md.name == name for md in _wraps(o))]


def CreateShrinkWrap(*args, **kwargs):
    """Deform > ShrinkWrap (default options): the selected objects wrapped onto the mesh selected last."""
    _runtime("CreateShrinkWrap", args, kwargs)
    from ..operators import deformers
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    sel = _shim._selection()
    if sel:
        bpy.context.view_layer.objects.active = sel[-1]
    deformers.create(bpy.context, 'SHRINK_WRAP')
    _shim._view_layer()
    return None


def SetShrinkWrapTarget(*args, **kwargs):
    """Deform > ShrinkWrap > Set Target: the wrapped object (selected first) shrinks onto the mesh selected last."""
    _runtime("SetShrinkWrapTarget", args, kwargs)
    from ..operators import maya_deform_nodes as mdn
    mds, target = _wrap_pick("SetShrinkWrapTarget")
    for md in mds:
        mdn.set_target(md, target)
    _shim._view_layer()
    return None


def RemoveShrinkWrapTarget(*args, **kwargs):
    """Deform > ShrinkWrap > Remove Target: the mesh selected last is no longer the wrapped object's target."""
    _runtime("RemoveShrinkWrapTarget", args, kwargs)
    from ..operators import maya_deform_nodes as mdn
    mds, target = _wrap_pick("RemoveShrinkWrapTarget")
    for md in mds:
        if mdn.target_of(md) is target:
            mdn.set_target(md, None)
    _shim._view_layer()
    return None


def SetShrinkWrapInnerObject(*args, **kwargs):
    """Deform > ShrinkWrap > Set Inner Object: points are pushed out from the mesh selected last onto the target
    (projection Toward Inner Object)."""
    _runtime("SetShrinkWrapInnerObject", args, kwargs)
    from ..operators import maya_deform_nodes as mdn
    mds, inner = _wrap_pick("SetShrinkWrapInnerObject")
    for md in mds:
        mdn.set_inner(md, inner)
    _shim._view_layer()
    return None


def RemoveShrinkWrapInnerObject(*args, **kwargs):
    """Deform > ShrinkWrap > Remove Inner Object: the mesh selected last is no longer the inner object."""
    _runtime("RemoveShrinkWrapInnerObject", args, kwargs)
    from ..operators import maya_deform_nodes as mdn
    mds, inner = _wrap_pick("RemoveShrinkWrapInnerObject")
    for md in mds:
        if mdn.inner_of(md) is inner:
            mdn.set_inner(md, None)
    _shim._view_layer()
    return None


def _target_wraps(cmd):
    """(the shrinkWraps whose target is selected last, the other selected meshes)."""
    from ..operators import maya_deform_nodes as mdn
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    sel = _shim._selection()
    if len(sel) < 2:
        raise RuntimeError(f"{cmd}: select the surfaces, then the shrinkWrap's target")
    target = sel[-1]
    mds = [md for o in bpy.context.scene.objects for md in _wraps(o) if mdn.target_of(md) is target]
    if not mds:
        raise RuntimeError(f"{cmd}: {target.name} is no shrinkWrap's target")
    return mds, [o for o in sel[:-1] if o.type == 'MESH']


def AddShrinkWrapSurfaces(*args, **kwargs):
    """Deform > ShrinkWrap > Add Surfaces: the selected meshes join the shrinkWrap of the target selected last
    (the same node, the same settings)."""
    _runtime("AddShrinkWrapSurfaces", args, kwargs)
    from ..operators import deformers, maya_deform_nodes as mdn
    mds, surfaces = _target_wraps("AddShrinkWrapSurfaces")
    model = mds[0]
    for ob in surfaces:
        if any(md.name == model.name for md in _wraps(ob)):
            continue
        mdn.copy_shrink_wrap(model, ob, deformers._weights(ob, model.name, None))
    _shim._view_layer()
    return None


def RemoveShrinkWrapSurfaces(*args, **kwargs):
    """Deform > ShrinkWrap > Remove Surfaces: the selected meshes leave the shrinkWrap of the target selected
    last (their own points again)."""
    _runtime("RemoveShrinkWrapSurfaces", args, kwargs)
    mds, surfaces = _target_wraps("RemoveShrinkWrapSurfaces")
    names = {md.name for md in mds}
    for ob in surfaces:
        for md in [m for m in _wraps(ob) if m.name in names]:
            vg = ob.vertex_groups.get(md.name) if hasattr(ob, "vertex_groups") else None
            ob.modifiers.remove(md)
            if vg is not None:
                ob.vertex_groups.remove(vg)
    _shim._view_layer()
    return None


def _wrap_node(name):
    """The shrinkWrap modifiers named ``name`` (one Maya shrinkWrap node), else []."""
    return [md for o in bpy.context.scene.objects for md in _wraps(o) if md.name == name]


def listConnections(*args, **kwargs):
    """``listConnections``; also a kit shrinkWrap's ``targetGeom`` / ``innerGeom`` (the target / inner object) and
    the node's sources (its surfaces, target and inner object)."""
    from ..operators import maya_deform_nodes as mdn
    names = [str(a) for a in _flatten(args)]
    kw = {k: v for k, v in kwargs.items() if k not in ("source", "s", "destination", "d")}
    src = kwargs.get("source", kwargs.get("s", True))
    dst = kwargs.get("destination", kwargs.get("d", True))
    if len(names) == 1 and not kw and src:
        node, _dot, attr = names[0].partition(".")
        mds = _wrap_node(node)
        if mds and attr in ("targetGeom", "innerGeom") and not dst:
            ob = mdn.target_of(mds[0]) if attr == "targetGeom" else mdn.inner_of(mds[0])
            return [ob.name] if ob is not None else None
        if mds and not attr and not dst:
            out = [o.name for o in _members(node)]
            out += [o.name for o in (mdn.target_of(mds[0]), mdn.inner_of(mds[0])) if o is not None]
            return list(dict.fromkeys(out)) or None
    return _BASE["listConnections"](*args, **kwargs)


def attributeQuery(*args, **kwargs):
    """``attributeQuery``; also a kit shrinkWrap's attributes (Maya's node has targetGeom / innerGeom, no
    targetSurfaces)."""
    names = [str(a) for a in _flatten(args)]
    node = kwargs.get("node", kwargs.get("n"))
    if len(names) == 1 and node is not None and set(kwargs) <= {"node", "n", "exists", "ex"} and \
            (kwargs.get("exists") or kwargs.get("ex")) and _wrap_node(str(node)):
        from . import cmds_deform_ops2
        known = set(cmds_deform_ops2.DEFAULTS["shrinkWrap"])
        return names[0] in known | {"targetGeom", "innerGeom", "envelope", "input", "outputGeometry"}
    return _BASE["attributeQuery"](*args, **kwargs)


# --- the startup cameras ------------------------------------------------------------------------------------------

def setAttr(*args, **kwargs):
    """``setAttr``; also a startup camera transform's plug (``persp.translate``) in a scene a script emptied of them: the four
    cameras come back first, as a new Maya scene has them (an edit; looking a name up never adds them)."""
    flat = list(_flatten(args))
    if flat and isinstance(flat[0], str) and "." in flat[0]:
        base = flat[0].split(".", 1)[0].rsplit("|", 1)[-1]
        if base in _shim.DEFAULT_CAMERAS and bpy.data.objects.get(base) is None:
            from ..operators import startup_cameras
            scene = bpy.context.scene
            if not startup_cameras.names(scene):
                startup_cameras.ensure(scene, bpy.context.view_layer)
    return _BASE["setAttr"](*args, **kwargs)


# --- Modify > Convert > Fluid to Polygons -------------------------------------------------------------------------

def FluidsToPolygons(*args, **kwargs):
    """Modify > Convert > Fluid to Polygons: a ``polySurfaceN`` mesh per selected fluid container, selected after.
    The kit's containers hold no density (Blender's fluid needs a domain mesh and a bake), so the mesh has no faces
    until there is one to read."""
    _runtime("FluidsToPolygons", args, kwargs)
    from ..operators import naming
    fluids = [o for o in _shim._selection() if o.get("allset_shape_type") == "fluidShape"]
    if not fluids:
        raise RuntimeError("FluidsToPolygons: select fluid containers")
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    made = []
    for _fluid in fluids:
        taken = _r11b()._taken()
        n = naming.next_number("polySurface", taken, taken, "polySurfaceShape")
        me = bpy.data.meshes.new(f"polySurfaceShape{n}")
        ob = bpy.data.objects.new(f"polySurface{n}", me)
        (bpy.context.collection or bpy.context.scene.collection).objects.link(ob)
        _shim.new_rotation_mode(ob)
        made.append(ob)
    _shim._view_layer()
    _shim._select_only(made)
    return [o.name for o in made]
