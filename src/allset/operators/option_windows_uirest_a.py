# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uirest lane a (parity/ui, GUI Maya 2027.3 recordings); same spec as
operators/option_windows_spec.py.

The option boxes of commands the kit already runs (until now through Blender's Adjust Last Operation panel or the
kit's own operator dialog). Titles, command buttons, labels, order, defaults and choices follow GUI Maya 2027.3;
each window belongs to its menu path (``paths``), so the plain menu click runs it with the saved values (Maya's option
variables) once they have been applied or saved, and the menu's kit action otherwise. Every field shown drives the
command (the kit operator, or the kit's maya.cmds look-alike that the parity scenarios check); Maya fields Blender
can't honour are the greyed "Not in Blender" lines (``missing``).

File commands (Save Scene As, Create Reference, Alembic / GPU / geometry cache, weight maps): like Maya, the window
holds the options and its command button asks for the file (``allset.uirest_a_file``, operators/uirest_a_ops.py),
which then runs with them (``FILE_RUNS``).
"""

import json

import bpy

from .option_windows import F, Window


def _cmds():
    from ..command_line import cmds_shim
    return cmds_shim


def _object_mode(context):
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _need(items, text):
    if not items:
        raise RuntimeError(text)
    return items


def _hier_fields():
    """The rows Maya's channel commands start with (Delete Channels / Static Channels)."""
    return [F("hierarchy", "Hierarchy:", "enum", "Selected", items=("Selected", "Below")),
            F("channels", "Channels:", "enum", "All keyable", items=("All keyable", "From Channel Box")),
            F("driven", "Driven channels:", "bool", False),
            F("shapes", "Shapes:", "bool", True)]


_CONTROL_POINTS = "Control points (Blender animates no vertices: shape keys are the Shapes)"


# --- File -----------------------------------------------------------------------------------------------------------

FILE_RUNS = {}       # window key -> fn(context, filepath, values): the command after the file was picked


def _ask_file(key, glob, save=False, name=""):
    """The window's command: ask for the file (the kit's file browser), then run ``FILE_RUNS[key]``."""
    def run(context, v):
        bpy.ops.allset.uirest_a_file('INVOKE_DEFAULT', key=key, values=json.dumps(v), filter_glob=glob,
                                     save=save, filepath=name)
        return {'FINISHED'}
    return run


def _file(key):
    def deco(fn):
        FILE_RUNS[key] = fn
        return fn
    return deco


@_file("a_save_scene_as")
def _save_as(context, path, v):
    if v["file_type"] == "mayaAscii":
        # Maya ASCII: the kit's .ma writer (File > Export All, Files of type Maya ASCII)
        if not path.lower().endswith(".ma"):
            path += ".ma"
        return bpy.ops.allset.file_export_all('EXEC_DEFAULT', filepath=path, export_type='MA')
    if not path.lower().endswith(".blend"):
        path += ".blend"
    return bpy.ops.wm.save_as_mainfile('EXEC_DEFAULT', filepath=path)


_NS_MODES = ("Use selected namespace as parent and add new namespace (file name)",
             "Use selected namespace as parent and add new namespace string:",
             "Merge into selected namespace and rename incoming objects that match")


def _namespace(v):
    if not v["use_namespaces"]:
        raise RuntimeError("Use namespaces off is not in the kit: a reference always gets its namespace.")
    if v["namespace_mode"] == _NS_MODES[2]:
        raise RuntimeError("Merge into selected namespace is not in the kit: a reference gets its own namespace.")
    return v["namespace"].strip() if v["namespace_mode"] == _NS_MODES[1] else ""


@_file("a_create_reference")
def _create_reference(context, path, v):
    return bpy.ops.allset.create_reference('EXEC_DEFAULT', filepath=path, namespace=_namespace(v))


def _reference_fields():
    return [F("use_namespaces", "", "bool", True, text="Use namespaces"),
            F("namespace_mode", "", "enum", _NS_MODES[0], items=_NS_MODES),
            F("namespace", "", "string", "")]


_REFERENCE_MISSING = ("Deferred / Lock (a linked Blender library loads at once and stays editable through overrides)",
                      "Group / Group Name / Locator", "File type (the kit references .blend scenes)",
                      "Load Settings / Reserve unloaded namespaces", "Shared Nodes: Display layers / Shading networks")


def _alembic_range(context, v, choice="time_range"):
    """(start, end) of a cache's Cache time range (Current frame / Render settings / Time Slider / Start/End)."""
    sc = context.scene
    r = v[choice]
    if r == "Current frame":
        return sc.frame_current, sc.frame_current
    if r == "Render settings":
        return sc.frame_start, sc.frame_end
    if r == "Start/End":
        return int(round(v["start_end"][0])), int(round(v["start_end"][1]))
    if sc.use_preview_range:
        return sc.frame_preview_start, sc.frame_preview_end
    return sc.frame_start, sc.frame_end


def _samples(step):
    """Maya's Step / Evaluate every (frames) -> Blender's samples per frame (1 / step: whole numbers only)."""
    if step <= 0:
        raise RuntimeError("The step must be above 0.")
    n = 1.0 / step
    if abs(n - round(n)) > 1e-6:
        raise RuntimeError("Blender's Alembic writer samples a whole number of times per frame: use a step of "
                           "1, 0.5, 0.25 ...")
    return int(round(n))


def _abc_export(context, path, v, selected, ranged="time_range", step="step", extra=None):
    if not path.lower().endswith(".abc"):
        path += ".abc"
    start, end = _alembic_range(context, v, ranged)
    n = _samples(v[step])
    kw = dict(filepath=path, start=start, end=end, xsamples=n, gsamples=n, selected=selected)
    kw.update(extra or {})
    _object_mode(context)
    return bpy.ops.wm.alembic_export('EXEC_DEFAULT', **kw)


def _abc_extra(v):
    return dict(normals=not v["no_normals"], uvs=v["uv_write"], vcolors=v["color_sets"], face_sets=v["face_sets"],
                flatten=v["world_space"])


@_file("a_abc_export_all")
def _abc_all(context, path, v):
    return _abc_export(context, path, v, False, extra=_abc_extra(v))


@_file("a_abc_export_sel")
def _abc_sel(context, path, v):
    if not context.selected_objects:
        raise RuntimeError("No objects selected.")
    return _abc_export(context, path, v, True, extra=_abc_extra(v))


def _abc_import(context, path, v, parent=None):
    before = set(bpy.data.objects)
    res = bpy.ops.wm.alembic_import('EXEC_DEFAULT', filepath=path, set_frame_range=v.get("fit", False))
    new = [o for o in bpy.data.objects if o not in before]
    if parent is not None:
        for ob in new:
            if ob.parent is None:
                ob.parent = parent
    if v.get("set_current"):
        context.scene.frame_set(context.scene.frame_start)
    return res


@_file("a_abc_import")
def _abc_import_run(context, path, v):
    content = v["content"]
    if content == "Merge":
        raise RuntimeError("Merge is not in Blender's Alembic reader (Add or Import under current selection).")
    parent = None
    if content == "Import under current selection":
        parent = _need(context.selected_objects and [context.view_layer.objects.active or
                                                     context.selected_objects[0]],
                       "Select the object to import under.")[0]
    return _abc_import(context, path, v, parent)


@_file("a_abc_reference")
def _abc_reference(context, path, v):
    _namespace(v)
    return _abc_import(context, path, {})


@_file("a_gpu_import")
def _gpu_import(context, path, v):
    return _abc_import(context, path, v)


@_file("a_gpu_export_all")
def _gpu_all(context, path, v):
    return _abc_export(context, path, v, False, step="evaluate")


@_file("a_gpu_export_sel")
def _gpu_sel(context, path, v):
    if not context.selected_objects:
        raise RuntimeError("No objects selected.")
    return _abc_export(context, path, v, True, step="evaluate")


@_file("a_geo_cache_create")
def _geo_create(context, path, v):
    if not context.selected_objects:
        raise RuntimeError("Select the geometry to cache.")
    return _abc_export(context, path, v, True, step="evaluate")


@_file("a_geo_cache_export")
def _geo_export(context, path, v):
    if not context.selected_objects:
        raise RuntimeError("Select the geometry to cache.")
    return _abc_export(context, path, v, True, step="evaluate", extra={"flatten": v["space"] == "World"})


_WEIGHT_FORMATS = ("GIF", "SoftImage", "RLA", "TIFF", "SGI", "Alias", "IFF", "JPEG", "EPS", "Quantel")
_BLENDER_FORMATS = {"TIFF": "TIFF", "JPEG": "JPEG"}


@_file("a_export_weight_maps")
def _export_weight_maps(context, path, v):
    fmt = _BLENDER_FORMATS.get(v["format"])
    if fmt is None:
        raise RuntimeError(f"{v['format']} images are not written by Blender: choose TIFF or JPEG.")
    if v["value"] != "Luminance":
        raise RuntimeError("Export value Alpha is not in the kit: the weight maps are grey (Luminance).")
    sx = v["size_x"]
    sy = sx if v["keep_aspect"] else v["size_y"]
    if not path.lower().endswith(".weightmap"):
        path += ".weightMap"
    return bpy.ops.allset.export_weight_maps('EXEC_DEFAULT', filepath=path, size_x=sx, size_y=sy, file_format=fmt)


@_file("a_import_weight_maps")
def _import_weight_maps(context, path, v):
    return bpy.ops.allset.import_weight_maps('EXEC_DEFAULT', filepath=path)


@_file("a_assign_offline")
def _assign_offline(context, path, v):
    if v["apply_via"] != "Reference":
        raise RuntimeError("Apply via Import is not in the kit: offline edits go onto a reference.")
    return bpy.ops.allset.reference_offline('EXEC_DEFAULT', mode='ASSIGN', filepath=path)


# --- File > Optimize Scene Size ---------------------------------------------------------------------------------------

def _run_optimize(context, v):
    from ..command_line import cmds_cov11_ops, cmds_hypershade_ops
    _object_mode(context)
    if v["transforms"]:
        while True:
            doomed = cmds_cov11_ops._empty_transforms()
            if not doomed:
                break
            for ob in doomed:
                bpy.data.objects.remove(ob)
    if v["anim_curves"]:
        for act in [a for a in bpy.data.actions if a.users == 0]:
            bpy.data.actions.remove(act)
    if v["rendering"]:
        cmds_hypershade_ops.delete_unused()
    return {'FINISHED'}


_OPTIMIZE_MISSING = (
    "Remove invalid: NURBS surfaces + curves (Blender keeps no invalid curves)",
    "Remove empty: Sets, Partitions, Display layers, Render layers",
    "Remove unused: Animation clips, Poses, NURBS curves, NURBS Surfaces, Cached data, Deformers, Unused skin "
    "influences, Expressions, GroupID nodes, Locators, Constraints, Pair blends, Snapshot nodes, Unit conversion "
    "nodes, Referenced items, Brushes",
    "Remove: Unknown nodes; Remove duplicate: Shading networks",
    "Optimize Now (per row)")


# --- Edit -----------------------------------------------------------------------------------------------------------

def _channel_refs(context, v):
    from . import key_scope
    scope = key_scope.KeyScope.of({**v, "time_range": "All"})
    if not key_scope.scope_nodes(context, scope):
        raise RuntimeError("Nothing selected.")
    return key_scope.scope_curves(context, scope)


def _remove_ref(ref):
    if ref.part == "driver":
        ref.node.id_data.animation_data.drivers.remove(ref.fc)
    elif ref.coll is not None:
        ref.coll.remove(ref.fc)


def _run_delete_channels(context, v):
    for ref in _channel_refs(context, v):
        _remove_ref(ref)       # the channel keeps the value it shows (Maya)
    return {'FINISHED'}


def _run_delete_static(context, v):
    from .history import _static
    for ref in _channel_refs(context, v):
        if _static(ref.fc):
            _remove_ref(ref)
    return {'FINISHED'}


def _run_lod_create(context, v):
    return bpy.ops.allset.lod('EXEC_DEFAULT', action='CREATE')


def _run_lod_generate(context, v):
    from . import lod
    if not v["lod_1"]:
        return {'FINISHED'}       # no level to make
    _object_mode(context)
    meshes = _need([o for o in context.selected_objects if o.type == 'MESH'], "Select meshes to generate LOD meshes.")
    out = lod.generate(context, meshes, percent=v["percentage"])
    if not v["copy_skin"]:
        for ob in out:
            for m in [m for m in ob.modifiers if m.type == 'ARMATURE']:
                ob.modifiers.remove(m)
            ob.vertex_groups.clear()
    group = lod.lod_group_of(meshes[0])
    if group is not None:
        for o in context.selected_objects:
            o.select_set(False)
        group.select_set(True)
        context.view_layer.objects.active = group
    return {'FINISHED'}


# --- Create / Select ------------------------------------------------------------------------------------------------

def _run_image_plane(context, v):
    # a Blender image empty always draws its image's aspect: Maintain Pic Aspect Ratio (Maya's default) is the only
    # way; the height follows the width like Maya's linked fields
    if not v["keep_ratio"]:
        raise RuntimeError("Maintain Pic Aspect Ratio off is not in Blender: an image plane draws its image's "
                           "aspect.")
    _object_mode(context)
    if abs(v["height"] - 10.0) > 1e-9 and abs(v["width"] - 10.0) <= 1e-9:
        _cmds().imagePlane(height=v["height"])        # the height was the field changed: the width follows
    else:
        _cmds().imagePlane(width=v["width"])
    return {'FINISHED'}


def _run_create_set(context, v):
    if v["exclusive"] or v["make_exclusive"]:
        raise RuntimeError("Add to a partition is not in the kit (no partitions to add the set to).")
    return bpy.ops.allset.create_set('EXEC_DEFAULT', name=v["name"].strip())


def _run_select_similar(context, v):
    if context.mode == 'EDIT_MESH':
        return bpy.ops.mesh.select_similar('EXEC_DEFAULT', threshold=v["tolerance"])
    _cmds().SelectSimilar()
    return {'FINISHED'}


def _run_contiguous(context, v):
    return bpy.ops.allset.select_loops('EXEC_DEFAULT', ring=False)


# --- Modify ---------------------------------------------------------------------------------------------------------

def _run_soft_mod(context, v):
    c = _cmds()
    if context.mode == 'OBJECT' and not context.selected_objects:
        raise RuntimeError("Select objects or components to deform.")
    c.softMod(falloffRadius=v["radius"], falloffMode=0 if v["mode"] == "Volume" else 1,
              falloffMasking=v["mask"], falloffAroundSelection=v["around"])
    return {'FINISHED'}


_MOVE = ("Object", "Parent", "Grandparent")


def snap_points(context, count, move="Object", snap_type="Left"):
    """Modify > Snap Align Objects > Point to Point / 2 / 3 Points with Maya's options: Move = the object the points
    are on, its parent or grandparent (same move); 2 Points Snap type = which point lands exactly (Left = the first,
    Middle = the midpoint, Right = the second)."""
    from ..command_line import cmds_r11a_ops
    from . import snap_align
    if move == "Object" and snap_type == "Left":
        getattr(_cmds(), {1: "SnapPointToPoint", 2: "Snap2PointsTo2Points", 3: "Snap3PointsTo3Points"}[count])()
        return
    picked = cmds_r11a_ops._picked_points()
    if len(picked) < 2 * count:
        raise RuntimeError(f"Select {count} point(s) on the object to move, then {count} on the target")
    for ob in {o for o, _i in picked}:
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
    src, dst = picked[:count], picked[-count:]

    def world(o, i):
        return o.matrix_world @ o.data.vertices[i].co
    a = [world(o, i) for o, i in src]
    b = [world(o, i) for o, i in dst]
    m = snap_align.points_transform(a, b)
    if count == 2 and snap_type != "Left":
        moved = [m @ p for p in a]
        k = 1 if snap_type == "Right" else None
        here = (moved[0] + moved[1]) / 2 if k is None else moved[k]
        there = (b[0] + b[1]) / 2 if k is None else b[k]
        from mathutils import Matrix
        m = Matrix.Translation(there - here) @ m
    node = src[0][0]
    for _n in range(_MOVE.index(move)):
        if node.parent is None:
            raise RuntimeError(f"{node.name} has no {move.lower()} to move.")
        node = node.parent
    node.matrix_world = m @ node.matrix_world


def _snap(count):
    def run(context, v):
        snap_points(context, count, v["move"], v.get("snap_type", "Left"))
        return {'FINISHED'}
    return run


_NURBS_FORMATS = {"General": 2, "Count": 0, "Standard fit": 1, "Control points": 3}


def _run_nurbs_to_poly(context, v):
    _object_mode(context)
    srfs = _need([o for o in context.selected_objects if o.type == 'SURFACE'], "Select NURBS surfaces to convert.")
    c = _cmds()
    for s in srfs:
        c.nurbsToPoly(s.name, format=_NURBS_FORMATS[v["method"]], polygonType=0 if v["type"] == "Triangles" else 1)
    return {'FINISHED'}


_FORMS = {"Open": 0, "Periodic": 1, "Best guess": 2}


def _run_poly_to_curve(context, v):
    if not v["conform"]:
        raise RuntimeError("Conform to Smooth Mesh Preview off is not in the kit (the curve follows the cage).")
    _cmds().polyToCurve(form=_FORMS[v["form"]], degree=int(v["degree"].split()[0]))
    return {'FINISHED'}


# --- Display / Windows ----------------------------------------------------------------------------------------------

def _run_poly_count(context, v):
    for area in (context.screen.areas if context.screen else ()):
        if area.type == 'VIEW_3D':
            ov = area.spaces.active.overlay
            ov.show_stats = not ov.show_stats
    return {'FINISHED'}


def _view3d_spaces(context):
    return [a.spaces.active for a in (context.screen.areas if context.screen else ()) if a.type == 'VIEW_3D']


_EDGE_DISPLAY = ("Standard", "Soft/Hard", "Hard (color)", "Hard")


def _run_custom_poly_display(context, v):
    """Custom Polygon Display: the fields Blender has as 3D View overlays / shading (every 3D View: Blender's
    overlays are per view, not per object)."""
    for sp in _view3d_spaces(context):
        ov = sp.overlay
        ov.show_vertex_normals = v["vtx_normals"]
        ov.show_edge_crease = v["crease_edges"]
        ov.show_face_center = v["face_centers"]
        ov.show_face_normals = v["face_normals"]
        ov.show_edge_sharp = v["edges"] in ("Soft/Hard", "Hard (color)", "Hard")
        ov.normals_length = v["normals_size"]
        sp.shading.show_backface_culling = v["backface"] != "Off"
        if v["color_shaded"]:
            sp.shading.color_type = 'VERTEX'
        elif sp.shading.color_type == 'VERTEX':
            sp.shading.color_type = 'MATERIAL'
    return {'FINISHED'}


def _run_hypergraph(context, v):
    return bpy.ops.allset.open_editor('EXEC_DEFAULT', ui_type='DRIVERS')


# --- Mesh -----------------------------------------------------------------------------------------------------------

def _run_conform(context, v):
    from . import units
    _object_mode(context)
    meshes = _need([o for o in context.selected_objects if o.type == 'MESH'], "Select the meshes to conform.")
    target = context.view_layer.objects.active if len(meshes) > 1 else None
    k = units.maya_unit(context.scene)
    for ob in meshes:
        if ob is target:
            continue
        mod = ob.modifiers.new("conform", 'SHRINKWRAP')
        if v["projection"] == "Along Normals":
            mod.wrap_method = 'PROJECT'
            mod.use_project_z = False
            mod.use_negative_direction = mod.use_positive_direction = True
        else:
            mod.wrap_method = 'NEAREST_SURFACEPOINT'
        mod.offset = v["offset"] * k
        if target is not None:
            mod.target = target
    return {'FINISHED'}


def _mesh_names(context, text):
    from ..command_line import cmds_shim
    return [o.name for o in _need([o for o in cmds_shim._selection() if o.type == 'MESH'], text)]


def _run_remesh(context, v):
    _object_mode(context)
    kw = {"collapseThreshold": v["collapse"], "tessellateBorders": v["borders"]}
    if v["max_edge_mode"] == "Custom:":
        kw["maxEdgeLength"] = v["max_edge"]
    _cmds().polyRemesh(*_mesh_names(context, "Select meshes to remesh."), **kw)
    return {'FINISHED'}


def _run_retopo(context, v):
    _object_mode(context)
    if v["symmetry"]:
        raise RuntimeError("Symmetry is not in the kit's Retopologize (Blender's QuadriFlow).")
    _cmds().polyRetopo(*_mesh_names(context, "Select meshes to retopologize."), targetFaceCount=v["faces"],
                       preprocessMesh=v["preprocess"], topologyRegularity=v["regularity"],
                       faceUniformity=v["uniformity"], anisotropy=v["anisotropy"], replaceOriginal=not v["keep"])
    return {'FINISHED'}


def _clipboard(action):
    def run(context, v):
        kw = {"uvCoordinates": v["uv"], "shader": v["shader"], "color": v["color"]}
        _cmds().polyClipboard(**{action: True}, **kw)
        return {'FINISHED'}
    return run


_SAMPLE = {"World": 0, "Local": 1, "UV": 2, "Component": 3, "Topology": 4}
_SETS = {"Off": 0, "Current": 1, "All": 2}


def _run_transfer_attributes(context, v):
    _object_mode(context)
    names = _mesh_names(context, "Select the source mesh, then the target meshes.")
    if len(names) < 2:
        raise RuntimeError("Select the source mesh, then the target meshes.")
    _cmds().transferAttributes(*names, transferPositions=int(v["position"] == "On"), transferUVs=_SETS[v["uvs"]],
                               sampleSpace=_SAMPLE[v["space"]],
                               searchMethod=0 if v["search"] == "Closest along normal" else 3)
    return {'FINISHED'}


def _run_transfer_shading(context, v):
    _object_mode(context)
    names = _mesh_names(context, "Select the source mesh, then the target meshes.")
    _cmds().transferShadingSets(*names, sampleSpace=0 if v["space"] == "World" else 1,
                                searchMethod=0 if v["search"] == "Closest along normal" else 3)
    return {'FINISHED'}


def _run_transform_component(context, v):
    return bpy.ops.allset.transform_component('INVOKE_DEFAULT', random=v["random"])


def _run_split_projected(context, v):
    res = bpy.ops.mesh.knife_project('EXEC_DEFAULT')
    if v["mode"] == "Split and detach edges" and 'FINISHED' in res:
        bpy.ops.mesh.edge_split('EXEC_DEFAULT', type='EDGE')
    return res


def _texture_borders(me):
    """Edge indices on a UV border of ``me``'s active UV map (the two faces' UVs differ at an end)."""
    uv = me.uv_layers.active
    if uv is None:
        return set()
    corners = {}
    for poly in me.polygons:
        for li in poly.loop_indices:
            corners.setdefault(me.loops[li].vertex_index, {})[poly.index] = tuple(round(x, 6) for x in uv.data[li].uv)
    faces_of = {}
    for poly in me.polygons:
        for ek in poly.edge_keys:
            faces_of.setdefault(ek, []).append(poly.index)
    out = set()
    for e in me.edges:
        fs = faces_of.get(e.key, [])
        if len(fs) == 1:
            out.add(e.index)
        elif len(fs) == 2 and any(corners[vi][fs[0]] != corners[vi][fs[1]] for vi in e.vertices):
            out.add(e.index)
    return out


def _run_soften_harden(context, v):
    if v["method"] == "Angle":
        return bpy.ops.allset.soften_harden('EXEC_DEFAULT', angle=v["angle"])
    # Texture Borders: UV border edges hard, every other edge soft
    meshes = _need([o for o in context.selected_objects if o.type == 'MESH'], "Select meshes.")
    mode = context.mode
    _object_mode(context)
    for ob in meshes:
        me = ob.data
        hard = _texture_borders(me)
        attr = me.attributes.get("sharp_edge") or me.attributes.new("sharp_edge", 'BOOLEAN', 'EDGE')
        attr.data.foreach_set("value", [e.index in hard for e in me.edges])
        me.update()
    if mode == 'EDIT_MESH':
        bpy.ops.object.mode_set(mode='EDIT')
    return {'FINISHED'}


def _run_color_set(context, v):
    _object_mode(context)
    for name in _mesh_names(context, "Select meshes."):
        _cmds().polyColorSet(name, create=True, clamped=v["clamped"], representation=v["component"],
                             perInstance=v["sharing"] != "Shared")
    return {'FINISHED'}


# --- Curves / Surfaces ----------------------------------------------------------------------------------------------

_SHAPE = {"Ignore": 0, "Preserve": 1, "Blend": 2}


def _run_open_close_curve(context, v):
    if v["shape"] == "Blend":
        raise RuntimeError("Shape Blend is not in the kit (Ignore or Preserve).")
    _object_mode(context)
    c = _cmds()
    for o in _need([o for o in c._selection() if o.type == 'CURVE'], "Select curves to open or close."):
        c.closeCurve(o.name, preserveShape=_SHAPE[v["shape"]], replaceOriginal=not v["keep_original"])
    return {'FINISHED'}


def _run_open_close_surface(context, v):
    if v["shape"] == "Blend":
        raise RuntimeError("Shape Blend is not in the kit (Ignore or Preserve).")
    _object_mode(context)
    c = _cmds()
    for o in _need([o for o in c._selection() if o.type == 'SURFACE'], "Select surfaces to open or close."):
        c.closeSurface(o.name, direction=("U", "V", "Both").index(v["direction"]), preserveShape=_SHAPE[v["shape"]],
                       replaceOriginal=not v["keep_original"])
    return {'FINISHED'}


# --- Deform / Skin --------------------------------------------------------------------------------------------------

def _run_blend_shape_remove(context, v):
    """Remove Blend Shape Target: the selected target shapes (or the named target) leave the base's (last picked)
    blend shape; Specify node = only when the base's blend shape node has that name."""
    base = context.active_object
    if base is None or base.type != 'MESH' or base.data.shape_keys is None:
        raise RuntimeError("Select the target shapes, then the base object with a blend shape node last.")
    keys = base.data.shape_keys
    if v["specify"]:
        node = v["node"].strip()
        if not node:
            raise RuntimeError("Specify the blendShape node.")
        if keys.name != node:
            raise RuntimeError(f"{node} is not a blendShape node of {base.name}.")
    if v["specify_target"]:
        names = [v["target"].strip()]
    else:
        names = [o.name for o in context.selected_objects if o is not base]
    names = [n for n in names if n and n in keys.key_blocks and keys.key_blocks[n] != keys.reference_key]
    if not names:
        raise RuntimeError("No blend shape target to remove: select the targets (or specify one), then the base.")
    for n in names:
        base.shape_key_remove(keys.key_blocks[n])
    return {'FINISHED'}


def _run_mirror_deformer_weights(context, v):
    if v["across"] != "YZ":
        raise RuntimeError("Blender mirrors weights across its YZ plane only (Mirror across: YZ).")
    return bpy.ops.object.vertex_group_mirror('EXEC_DEFAULT')


# --- the windows ----------------------------------------------------------------------------------------------------

_RANGE4 = ("Current frame", "Render settings", "Time Slider", "Start/End")
_RANGE3 = ("Render settings", "Time Slider", "Start/End")


def _range_enabled(values, name):
    if name == "start_end":
        return values.get("time_range") == "Start/End"
    return True


def _abc_export_fields():
    return [
        F("time_range", "Cache time range:", "enum", "Time Slider", items=_RANGE4),
        F("start_end", "Start/End", "float2", (1.0, 120.0)),
        F("step", "Step:", "float", 1.0, lo=0.0, hi=100.0),
        F("no_normals", "", "bool", False, text="No Normals"),
        F("uv_write", "", "bool", False, text="UV Write"),
        F("color_sets", "", "bool", False, text="Write Color Sets"),
        F("face_sets", "", "bool", False, text="Write Face Sets"),
        F("world_space", "", "bool", False, text="World Space")]


_ABC_MISSING = ("Frame relative sample / Low / High (Blender samples whole frames)",
                "Pre-Roll: Start: / Step: (no pre-roll)",
                "Attribute / Attribute Prefix (Blender writes the custom properties or none)",
                "Verbose, Renderable Only, Strip Namespaces, Whole Frame Geo, Write Visibility, Filter Euler "
                "Rotations, Write Creases, Write UV Sets (Blender's writer has no such options)",
                "Per Frame Callback MEL:, Post Job Callback MEL:, Per Frame Callback Python:, Post Job Callback "
                "Python: (no callbacks)")


def _gpu_export_fields():
    return [F("time_range", "Cache time range:", "enum", "Time Slider", items=_RANGE4),
            F("start_end", "Start/End:", "float2", (1.0, 120.0)),
            F("evaluate", "Evaluate every", "float", 1.0, lo=0.0, hi=100.0)]


_GPU_MISSING = ("Save every (every evaluated frame is saved)",
                "Optimize Hierarchy / Optimization Threshold, Optimize Animations for Motion Blur",
                "Write Materials, Tessellation (the kit writes an Alembic file: Blender has no GPU cache)")


def _geo_fields(space=False):
    out = [F("time_range", "Cache time range:", "enum", "Time Slider", items=_RANGE3),
           F("start_end", "Start/End", "float2", (1.0, 10.0)),
           F("evaluate", "Evaluate every", "float", 1.0, lo=0.0, hi=100.0)]
    if space:
        out.insert(0, F("space", "Store points in:", "enum", "Local", items=("Local", "World")))
    return out


_GEO_MISSING = ("Cache directory / Cache name / Use Cache Name as Prefix (the file browser names the file)",
                "Cache Format mcx / mcc, File distribution, One file per geometry, Store points as (the kit writes "
                "one Alembic file: Blender has no Maya cache format)", "Save every (every evaluated frame is saved)")


def _blend_remove_enabled(values, name):
    if name == "node":
        return values["specify"]
    if name == "target":
        return values["specify_target"]
    return True


WINDOWS = [
    # File
    Window("a_save_scene_as", "Save Scene As Options", "Save Scene As", ("allset.save_scene_as", {}), [
        F("file_type", "File type:", "enum", "mayaBinary", items=("mayaAscii", "mayaBinary"))],
        _ask_file("a_save_scene_as", "*.blend;*.ma", save=True), paths=("File/Save Scene As...",),
        missing=("Default file extensions (always added)", "Copy texture maps / Copy jiggle files",
                 "Lock File, Asset Unpublished", "Use full names for attributes on nodes",
                 "Save Thumbnail/Playblast (Blender saves its own file preview)")),
    Window("a_optimize_scene", "Optimize Scene Size Options", "Optimize", ("outliner.orphans_purge", {}), [
        F("transforms", "", "bool", True, text="Transforms", heading="Remove empty:"),
        F("anim_curves", "", "bool", True, text="Animation curves", heading="Remove unused:"),
        F("rendering", "", "bool", True, text="Rendering nodes")], _run_optimize,
        paths=("File/Optimize Scene Size",), missing=_OPTIMIZE_MISSING),
    Window("a_assign_offline", "Assign Offline File Options", "Assign Offline File", None, [
        F("apply_via", "Apply via:", "enum", "Reference", items=("Reference", "Import"))],
        _ask_file("a_assign_offline", "*.json"), paths=("File/Assign Offline File...",),
        missing=("Assign offline edits to main scene", "File type (the kit's offline edits are a .json file)",
                 "Use namespaces / namespace options, Search for / Replace with",
                 "Use full names for attributes on nodes")),
    Window("a_create_reference", "Reference Options", "Reference", None, _reference_fields(),
           _ask_file("a_create_reference", "*.blend"), paths=("File/Create Reference...",),
           enabled=lambda values, name: name != "namespace" or values["namespace_mode"] == _NS_MODES[1],
           missing=_REFERENCE_MISSING),

    # Edit
    Window("a_delete_channels", "Delete Channels Options", "Delete", None, _hier_fields(), _run_delete_channels,
           paths=("Edit/Delete by Type/Channels",), missing=(_CONTROL_POINTS,)),
    Window("a_delete_static", "Delete Static Channels Options", "Delete", None, _hier_fields(), _run_delete_static,
           paths=("Edit/Delete by Type/Static Channels",), missing=(_CONTROL_POINTS,)),
    Window("a_lod_create", "Setup LOD Options", "Setup LOD", None, [], _run_lod_create,
           paths=("Edit/LOD (Level of Detail)/Create LOD Group",),
           missing=("Threshold Type: Distance / Screen Height Percentage (Blender shows every level: no "
                    "switching by distance)",)),
    Window("a_lod_generate", "Generate LOD Meshes Options", "Generate", None, [
        F("copy_skin", "", "bool", True, text="Copy Skin Weights"),
        F("lod_1", "", "bool", True, text="LOD_1"),
        F("percentage", "Percentage", "float", 33.3333, lo=0.0, hi=100.0)], _run_lod_generate,
        paths=("Edit/LOD (Level of Detail)/Generate LOD Meshes",),
        missing=("Reduction method: Vertex limit / Triangle limit (Percentage only)",
                 "Number of LOD levels (one level, LOD_1)",
                 "Preserve quads, Sharpness (Blender's Decimate collapse)",
                 "Symmetry type, Symmetry tolerance, Symmetry plane",
                 "Mesh borders, UV borders, Color borders, Material borders, Hard edges, Crease edges (weights)")),

    # Create
    Window("a_image_plane", "Create Image Plane Options", "Apply and Close", None, [
        F("width", "Width", "float", 10.0, lo=0.0, hi=1000.0),
        F("height", "Height", "float", 10.0, lo=0.0, hi=1000.0),
        F("keep_ratio", "", "bool", True, text="Maintain Pic Aspect Ratio")], _run_image_plane,
        paths=("Create/Free Image Plane",)),
    Window("a_create_set", "Create Set Options", "Apply and Close", ("allset.create_set", {}), [
        F("name", "Name:", "string", "set1"),
        F("exclusive", "", "bool", False, text="Only if exclusive", heading="Add to a partition:"),
        F("make_exclusive", "", "bool", False, text="By making exclusive")], _run_create_set,
        paths=("Create/Sets/Set",), missing=("Partition (the kit has no partitions to pick)",)),

    # Select
    Window("a_select_similar", "Select Similar Options", "Select", None, [
        F("tolerance", "Similarity Tolerance:", "float", 0.001, lo=0.0, hi=1.0)], _run_select_similar,
        paths=("Select/Similar",)),
    Window("a_contiguous_edges", "Select Contiguous Edges Options", "Select", None, [], _run_contiguous,
           paths=("Select/Contiguous Edges",),
           missing=("Maximum 2D angle / Maximum 3D angle (Blender's edge loop stops at poles, not by angle)",
                    "Limit number of edges selected / Edges either side")),

    # Modify
    Window("a_soft_mod", "Soft Modification Options", "Soft Modification", None, [
        F("radius", "Falloff radius:", "float", 5.0, lo=0.0, hi=100.0),
        F("mode", "Falloff mode:", "enum", "Volume", items=("Volume", "Surface")),
        F("mask", "Mask unselected:", "bool", True),
        F("around", "Falloff around selection:", "bool", False)], _run_soft_mod,
        paths=("Modify/Transformation Tools/Soft Modification Tool",),
        missing=("Color Feedback (no falloff colours in the viewport)", "Preserve history",
                 "Falloff based on: X / Y / Z (the falloff uses every axis)")),
    Window("a_snap_p2p", "Snap Point to Point Options", "Snap", ("allset.snap_points", {"count": 1}), [
        F("move", "Move:", "enum", "Object", items=_MOVE)], _snap(1),
        paths=("Modify/Snap Align Objects/Point to Point",)),
    Window("a_snap_2p", "Snap 2 Points to 2 Points Options", "Snap", ("allset.snap_points", {"count": 2}), [
        F("move", "Move:", "enum", "Object", items=_MOVE),
        F("snap_type", "Snap type:", "enum", "Left", items=("Left", "Middle", "Right"))], _snap(2),
        paths=("Modify/Snap Align Objects/2 Points to 2 Points",)),
    Window("a_snap_3p", "Snap 3 Point to 3 Point Options", "Snap", ("allset.snap_points", {"count": 3}), [
        F("move", "Move:", "enum", "Object", items=_MOVE)], _snap(3),
        paths=("Modify/Snap Align Objects/3 Points to 3 Points",)),
    Window("a_nurbs_to_poly", "Convert NURBS to Polygons Options", "Tessellate", ("object.convert", {"target": 'MESH'}),
           [F("type", "Type:", "enum", "Triangles", items=("Triangles", "Quads")),
            F("method", "Tessellation method:", "enum", "Standard fit", items=tuple(_NURBS_FORMATS))],
           _run_nurbs_to_poly, paths=("Modify/Convert/NURBS to Polygons",),
           missing=("Attach multiple output meshes / Merge tolerance", "Match render tessellation",
                    "Chord height ratio / Fractional tolerance / Minimal edge length / 3D delta (the kit's Standard "
                    "fit grid)")),
    Window("a_poly_to_curve", "Poly To Curve Options", "Convert", None, [
        F("form", "Form:", "enum", "Best guess", items=tuple(_FORMS)),
        F("conform", "", "bool", True, text="Conform to Smooth Mesh Preview"),
        F("degree", "Degree:", "enum", "3 Cubic", items=("1 Linear", "2", "3 Cubic", "5", "7"))], _run_poly_to_curve,
        paths=("Modify/Convert/Polygon Edges to Curve",)),

    # Display / Windows
    Window("a_poly_count", "Poly Count Options", "Apply and Close", None, [], _run_poly_count,
           paths=("Display/Heads Up Display/Poly Count",),
           missing=("HUD Poly Count: Cage / Smooth Mesh Preview (Blender's statistics count the evaluated mesh: "
                    "Smooth Mesh Preview)",)),
    Window("a_custom_poly_display", "Custom Polygon Display Options", "Apply and Close", None, [
        F("vtx_normals", "", "bool", False, text="Normals", heading="Vertices:"),
        F("edges", "Edges:", "enum", "Standard", items=_EDGE_DISPLAY),
        F("crease_edges", "", "bool", False, text="Crease edges", heading="Highlight:"),
        F("face_centers", "", "bool", False, text="Centers", heading="Face:"),
        F("face_normals", "", "bool", False, text="Normals"),
        F("normals_size", "Normals size:", "float", 0.4, lo=0.0, hi=100.0),
        F("color_shaded", "", "bool", False, text="Color in shaded display", heading="Color:"),
        F("backface", "Backface culling:", "enum", "Off", items=("Off", "On", "Keep wire", "Keep hard edges"))],
        _run_custom_poly_display, paths=("Display/Polygons/Custom Polygon Display",), click_saved=False,
        missing=("Objects affected: Selected / All (Blender's overlays are per 3D View: every object)",
                 "Vertices: Display, Backculling; Highlight: Crease vertices; Vertex Size",
                 "Highlight: Border edges, Texture borders; Edge width",
                 "Face: Triangles, Non-planar, Holes", "Show item numbers: Vertices / Edges / Face / UVs (Blender "
                 "shows indices only with its developer extras)", "UV Size, Texture coordinates: UV, UV topology",
                 "Color material channel / Material blend setting / Channels R G B",
                 "Display color as greyscale, Display alpha as greyscale",
                 "Backface culling: Keep wire / Keep hard edges (On)",
                 "Smooth Mesh Preview: Display, Edit, Division Levels, Display Subdivisions")),
    Window("a_hypergraph", "Hyper Graph Options (DG)", "Apply and Close", None, [], _run_hypergraph,
           paths=("Windows/General Editors/Hypergraph: Connections",), click_saved=False,
           missing=("Open Hypergraph: Create new Hypergraph panel / Use the first one (the kit opens its "
                    "connections editor in a window)",)),

    # Mesh
    Window("a_conform", "Conform Options", "Conform", ("object.modifier_add", {"type": 'SHRINKWRAP'}), [
        F("projection", "Projection:", "enum", "Along Normals", items=("Along Normals", "Closest Point")),
        F("offset", "Surface Offset:", "float", 0.0, lo=-100.0, hi=100.0)], _run_conform, paths=("Mesh/Conform",)),
    Window("a_remesh", "Remesh Options", "Remesh", ("object.modifier_add", {"type": 'REMESH'}), [
        F("max_edge_mode", "Max edge length:", "enum", "Automatic", items=("Automatic", "Custom:")),
        F("max_edge", "", "float", 1.0, lo=0.0, hi=100.0),
        F("collapse", "Collapse threshold (%):", "float", 20.0, lo=0.0, hi=100.0),
        F("borders", "Tessellate borders:", "bool", True)], _run_remesh, paths=("Mesh/Remesh",),
        enabled=lambda values, name: name != "max_edge" or values["max_edge_mode"] == "Custom:"),
    Window("a_retopo", "Retopologize Options", "Retopologize", ("object.quadriflow_remesh", {}), [
        F("keep", "Keep original:", "bool", False),
        F("preprocess", "Preprocess mesh:", "bool", True),
        F("faces", "Target face count:", "int", 1000, lo=1, hi=1000000),
        F("regularity", "Topology regularity:", "float", 0.5, lo=0.0, hi=1.0),
        F("uniformity", "Face uniformity:", "float", 0.0, lo=0.0, hi=1.0),
        F("anisotropy", "Anisotropy:", "float", 0.75, lo=0.0, hi=1.0),
        F("symmetry", "Symmetry:", "bool", False)], _run_retopo, paths=("Mesh/Retopologize",),
        missing=("Scan mesh for issues", "Tolerance (%) (QuadriFlow aims at the face count)",
                 "Preserve: Hard edges / Edges by angle / Edge component tags",
                 "Symmetry: Axis position / Axis (Blender's QuadriFlow has no symmetry plane)")),
    Window("a_copy_attributes", "Copy Attributes Options", "Apply and Close", ("allset.mesh_clipboard",
                                                                              {"action": 'COPY'}), [
        F("uv", "", "bool", True, text="UV", heading="Attributes:"), F("shader", "", "bool", True, text="Shader"),
        F("color", "", "bool", False, text="Color")], _clipboard("copy"),
        paths=("Mesh/Clipboard Actions/Copy Attributes",)),
    Window("a_paste_attributes", "Paste Attributes Options", "Apply and Close", ("allset.mesh_clipboard",
                                                                                {"action": 'PASTE'}), [
        F("uv", "", "bool", True, text="UV", heading="Attributes:"), F("shader", "", "bool", True, text="Shader"),
        F("color", "", "bool", False, text="Color")], _clipboard("paste"),
        paths=("Mesh/Clipboard Actions/Paste Attributes",)),
    Window("a_clear_clipboard", "Clear Clipboard Options", "Apply and Close", ("allset.mesh_clipboard",
                                                                              {"action": 'CLEAR'}), [
        F("uv", "", "bool", True, text="UV", heading="Attributes:"), F("shader", "", "bool", True, text="Shader"),
        F("color", "", "bool", False, text="Color")], _clipboard("clear"),
        paths=("Mesh/Clipboard Actions/Clear Clipboard",)),
    Window("a_transfer_attributes", "Transfer Attributes Options", "Transfer",
           ("object.modifier_add", {"type": 'DATA_TRANSFER'}), [
               F("position", "Vertex position:", "enum", "Off", items=("Off", "On")),
               F("uvs", "UV Sets:", "enum", "All", items=tuple(_SETS)),
               F("space", "Sample space:", "enum", "World", items=tuple(_SAMPLE)),
               F("search", "Search method:", "enum", "Closest to point",
                 items=("Closest along normal", "Closest to point"))], _run_transfer_attributes,
           paths=("Mesh/Transfer Attributes",),
           missing=("Vertex normal, Color Sets (the kit transfers positions and UVs)", "Sample space: UV",
                    "Mirroring / Flip UVs / Color borders")),
    Window("a_transfer_shading", "Transfer Shading Sets Options", "Transfer", ("allset.transfer_shading_sets", {}), [
        F("space", "Sample space:", "enum", "World", items=("World", "Local")),
        F("search", "Search method:", "enum", "Closest to point",
          items=("Closest along normal", "Closest to point"))], _run_transfer_shading,
        paths=("Mesh/Transfer Shading Sets",)),

    # Edit Mesh / Mesh Display
    Window("a_transform_component", "Transform Component - Vertex Options", "Transform Vertex", None, [
        F("random", "Random", "float", 0.0, lo=0.0, hi=1.0)], _run_transform_component, paths=("Edit Mesh/Transform",)),
    Window("a_split_projected", "Split mesh with projected curve options", "Split And Close", None, [
        F("mode", "", "enum", "Split", items=("Split", "Split and detach edges"))], _run_split_projected,
        paths=("Edit Mesh/Split Mesh with Projected Curve",), apply_text="Split",
        missing=("Tolerance (Blender's knife projection is exact)",)),
    Window("a_soften_harden", "Soften/Harden Edges Options", "Soft/Hard", ("allset.soften_harden", {}), [
        F("method", "Method:", "enum", "Angle", items=("Angle", "Texture Borders")),
        F("angle", "", "float", 30.0, lo=0.0, hi=180.0)], _run_soften_harden,
        paths=("Mesh Display/Soften/Harden Edges",),
        enabled=lambda values, name: name != "angle" or values["method"] == "Angle"),
    Window("a_empty_color_set", "Create Empty Color Set Options", "Apply and Close", None, [
        F("clamped", "", "bool", False, text="Clamped", heading="Color Range"),
        F("component", "Component Type", "enum", "RGBA", items=("A", "RGB", "RGBA")),
        F("sharing", "Color Set Sharing:", "enum", "Shared",
          items=("Shared", "Per Instance Shared", "Per Instance Unshared"))], _run_color_set,
        paths=("Mesh Display/Create Empty Set",)),

    # Curves / Surfaces
    Window("a_open_close_curve", "Open/Close Curve Options", "Open/Close", None, [
        F("shape", "Shape:", "enum", "Preserve", items=tuple(_SHAPE)),
        F("keep_original", "", "bool", False, text="Keep original")], _run_open_close_curve,
        paths=("Curves/Open/Close",),
        missing=("Shape: Blend, Blend bias:, Insert knot, Insert parameter: (Ignore / Preserve only)",)),
    Window("a_open_close_surface", "Open/Close Surface Options", "Open/Close", None, [
        F("direction", "Surface direction:", "enum", "V", items=("U", "V", "Both")),
        F("shape", "Shape:", "enum", "Preserve", items=tuple(_SHAPE)),
        F("keep_original", "", "bool", False, text="Keep original")], _run_open_close_surface,
        paths=("Surfaces/Open/Close",),
        missing=("Shape: Blend, Blend bias:, Insert Knot, Insert parameter: (Ignore / Preserve only)",)),

    # Deform
    Window("a_blend_shape_remove", "Remove Blend Shape Target Options", "Apply and Close", None, [
        F("specify", "Specify node:", "bool", False),
        F("node", "BlendShape node:", "string", ""),
        F("specify_target", "Specify target:", "bool", False),
        F("target", "Target name:", "string", "")], _run_blend_shape_remove,
        paths=("Deform/Blend Shape#2/Remove",), enabled=_blend_remove_enabled,
        missing=("Existing nodes (a Blender mesh has one blend shape: its shape keys)",)),
    Window("a_mirror_deformer_weights", "Mirror Deformer Weights Options", "Mirror", None, [
        F("across", "Mirror across:", "enum", "YZ", items=("XY", "YZ", "XZ"))], _run_mirror_deformer_weights,
        paths=("Deform/Mirror Deformer Weights",),
        missing=("Direction: Positive to negative (Blender's mirror swaps both sides of the group)",
                 "Create New Deformer", "Surface Association (Blender matches mirrored vertex positions)")),

    # Skin
    Window("a_export_weight_maps", "Export Skin Weight Map Options", "Export", ("allset.export_weight_maps", {}), [
        F("value", "Export value:", "enum", "Luminance", items=("Alpha", "Luminance")),
        F("size_x", "Map size X:", "int", 256, lo=1, hi=8192),
        F("size_y", "Map size Y:", "int", 256, lo=1, hi=8192),
        F("keep_aspect", "Keep aspect ratio:", "bool", True),
        F("format", "Image format:", "enum", "IFF", items=_WEIGHT_FORMATS)],
        _ask_file("a_export_weight_maps", "*.weightMap", save=True, name="skinMap.weightMap"),
        paths=("Skin/Export Weight Maps...",),
        enabled=lambda values, name: name != "size_y" or not values["keep_aspect"],
        missing=("Image format: GIF / SoftImage / RLA / SGI / Alias / IFF / EPS / Quantel (Blender writes TIFF and "
                 "JPEG of these)", "Export value: Alpha (grey Luminance maps)")),
    Window("a_import_weight_maps", "Import Skin Weight Map Options", "Import", ("allset.import_weight_maps", {}), [],
           _ask_file("a_import_weight_maps", "*.weightMap"), paths=("Skin/Import Weights Maps...",)),

    # Cache
    Window("a_abc_reference", "Reference Options", "Reference", None, _reference_fields(),
           _ask_file("a_abc_reference", "*.abc"), paths=("Cache/Alembic Cache/Reference Alembic...",),
           enabled=lambda values, name: name != "namespace" or values["namespace_mode"] == _NS_MODES[1],
           missing=_REFERENCE_MISSING + ("Namespaces (an Alembic file is read as a cache: no namespace)",)),
    Window("a_abc_import", "Alembic Import", "Import", None, [
        F("content", "File Content:", "enum", "Add",
          items=("Import to scene root", "Import under current selection", "Add", "Merge")),
        F("fit", "", "bool", False, text="Fit Time Range"),
        F("set_current", "", "bool", False, text="Set Current Time to Start Frame")],
        _ask_file("a_abc_import", "*.abc"), paths=("Cache/Alembic Cache/Import Alembic...",),
        missing=("Add non-matching content from file / Remove non-matching content from scene (Merge)", "Debug")),
    Window("a_abc_export_all", "Alembic Export", "Export All", None, _abc_export_fields(),
           _ask_file("a_abc_export_all", "*.abc", save=True), paths=("Cache/Alembic Cache/Export All to Alembic...",),
           enabled=_range_enabled, missing=_ABC_MISSING),
    Window("a_abc_export_sel", "Alembic Export", "Export Selection", None, _abc_export_fields(),
           _ask_file("a_abc_export_sel", "*.abc", save=True),
           paths=("Cache/Alembic Cache/Export Selection to Alembic...",), enabled=_range_enabled,
           missing=_ABC_MISSING),
    Window("a_geo_cache_create", "Create Geometry Cache Options", "Create", None, _geo_fields(),
           _ask_file("a_geo_cache_create", "*.abc", save=True), paths=("Cache/Geometry Cache/Create New Cache",),
           enabled=_range_enabled, missing=_GEO_MISSING),
    Window("a_geo_cache_export", "Export Geometry Cache Options", "Export", None, _geo_fields(space=True),
           _ask_file("a_geo_cache_export", "*.abc", save=True), paths=("Cache/Geometry Cache/Export Cache",),
           enabled=_range_enabled, missing=_GEO_MISSING),
    Window("a_gpu_import", "GPU Cache Import Options", "Import", None, [
        F("fit", "", "bool", False, text="Fit Time Range"),
        F("set_current", "", "bool", False, text="Set Current Time to Start Frame")],
        _ask_file("a_gpu_import", "*.abc"), paths=("Cache/GPU Cache/Import...",)),
    Window("a_gpu_export_all", "GPU Cache Export Options", "Export", None, _gpu_export_fields(),
           _ask_file("a_gpu_export_all", "*.abc", save=True), paths=("Cache/GPU Cache/Export All...",),
           enabled=_range_enabled, missing=_GPU_MISSING),
    Window("a_gpu_export_sel", "GPU Cache Export Options", "Export", None, _gpu_export_fields(),
           _ask_file("a_gpu_export_sel", "*.abc", save=True), paths=("Cache/GPU Cache/Export Selection...",),
           enabled=_range_enabled, missing=_GPU_MISSING),
]


# --- FX (nParticles / Fluids / nHair / nCache / Effects) ------------------------------------------------------------

def _run_fill_object(context, v):
    return bpy.ops.allset.fx_fill_object('EXEC_DEFAULT', resolution=max(2, v["resolution"]))


_EMIT_FROM = {"Omni": 'VERT', "Surface": 'FACE'}


def _run_emit_from_object(context, v):
    """nParticles > Emit from Object: a Blender particle system on each selected mesh (Omni = from the vertices,
    Surface = from the faces); Rate = particles per second over the scene's frame range, Speed / Speed random = the
    normal velocity and its randomness."""
    _object_mode(context)
    if v["emitter_type"] not in _EMIT_FROM:
        raise RuntimeError(f"Emitter type {v['emitter_type']} is not in Blender's particle emitter (Omni or "
                            "Surface).")
    meshes = _need([o for o in context.selected_objects if o.type == 'MESH'], "Select the objects to emit from.")
    sc = context.scene
    fps = sc.render.fps / sc.render.fps_base
    frames = sc.frame_end - sc.frame_start + 1
    for ob in meshes:
        mod = ob.modifiers.new(v["name"].strip() or "nParticle", 'PARTICLE_SYSTEM')
        ps = mod.particle_system.settings
        ps.emit_from = _EMIT_FROM[v["emitter_type"]]
        ps.frame_start, ps.frame_end = sc.frame_start, sc.frame_end
        ps.count = max(1, int(round(v["rate"] * frames / fps)))
        ps.normal_factor = v["speed"]
        ps.factor_random = v["speed_random"]
        ps.lifetime = frames
    return {'FINISHED'}


def _run_ncache(action, kind):
    def run(context, v):
        return bpy.ops.allset.ncache('EXEC_DEFAULT', action=action, kind=kind)
    return run


def _run_quick_smoke(style):
    def run(context, v):
        return bpy.ops.allset.fluid_quick_smoke('EXEC_DEFAULT', style=style)
    return run


def _run_hair(context, v):
    return bpy.ops.object.curves_empty_hair_add('EXEC_DEFAULT')


WINDOWS += [
    Window("a_fill_object", "Particle Fill Options", "Particle Fill", ("allset.fx_fill_object", {}), [
        F("resolution", "Resolution", "int", 10, lo=2, hi=200)], _run_fill_object, paths=("nParticles/Fill Object",),
        missing=("Solver, Fill Bounds Min X, Max X, Min Y, Max Y, Min Z, Max Z, Particle Density, Close Packing, "
                 "Double Walled (the kit fills the whole object on a grid)",)),
    Window("a_emit_from_object", "Emitter Options (Emit from Object)", "Create", None, [
        F("name", "Emitter name:", "string", ""),
        F("emitter_type", "Emitter type:", "enum", "Omni", items=("Omni", "Directional", "Surface", "Curve")),
        F("rate", "Rate (particles/sec):", "float", 100.0, lo=0.0, hi=100000.0),
        F("speed", "Speed:", "float", 1.0, lo=-1000.0, hi=1000.0),
        F("speed_random", "Speed random:", "float", 0.0, lo=0.0, hi=1000.0)], _run_emit_from_object,
        paths=("nParticles/Emit from Object",),
        missing=("Solver (Blender's particles have no nucleus solver)",
                 "Scale rate by object size:, Need parent UV (NURBS):, Cycle emission:, Cycle interval:, Tangent "
                 "speed:, Normal speed: (not in Blender's emitter)",
                 "Volume shape:, Volume offset X:, Volume offset Y:, Volume offset Z:, Volume sweep:, Section "
                 "radius:, Die on emission volume exit:, Away from center:, Away from axis:, Along axis:, Around "
                 "axis:, Random direction:, Directional speed:, Scale speed by size: (Directional / Volume / Curve "
                 "emitters are not in Blender)")),
    Window("a_3d_container", "Create 3D Container with Emitter Options", "Apply and Close", None, [],
           _run_quick_smoke('SMOKE'), paths=("Fluids/3D Container",), click_saved=False,
           missing=("X resolution:, Y resolution:, Z resolution:, X size:, Y size:, Z size: (Blender's Quick Smoke "
                    "fits its domain around the selection)",
                    "Add Emitter:, Emitter name:, Parent to container:, Emitter type:, Density rate, Heat rate, Fuel "
                    "rate, Fluid dropoff:, Cycle emission:, Cycle interval:, Volume shape:, Volume offset X:, Volume "
                    "offset Y:, Volume offset Z:, Volume sweep:, Section radius: (the selected mesh is the Mantaflow "
                    "flow object)")),
    Window("a_fluid_emit", "Emit from Object Options", "Apply and Close", None, [], _run_quick_smoke('SMOKE'),
           paths=("Fluids/Add/Edit Contents/Emit from Object",), click_saved=False,
           missing=("Emitter name:, Emitter type:, Density rate, Heat rate, Fuel Rate, Fluid dropoff:, Cycle "
                    "emission:, Cycle interval: (Blender's Quick Smoke flow object, Mantaflow's own settings)",)),
    Window("a_create_hair", "Create Hair Options", "Create Hairs", None, [], _run_hair,
           paths=("nHair/Create Hair",), click_saved=False,
           missing=("Output:, Create rest curves, Collide with mesh, U count:, V count:, Passive fill:, "
                    "Randomization:, Hairs Per Clump:, Edge bounded, Equalize, Points per hair:, Length:, Place "
                    "hairs into: (Blender's hair curves are combed with its own tools; no nHair system)",)),
    Window("a_ncache_nobject", "Create nCache Options", "Create", ("allset.ncache", {"action": 'CREATE',
                                                                                    "kind": 'NOBJECT'}), [],
           _run_ncache('CREATE', 'NOBJECT'), paths=("nCache/Create New Cache/nObject",), click_saved=False,
           missing=("Cache directory:, Cache name:, Cache format:, File distribution:, One file per object, Cache "
                    "time range:, Start/End, Evaluate every, Save every, Use cache name as prefix (Blender bakes "
                    "each simulation into its own cache over its frame range, saved with the file)",)),
    Window("a_ncache_fluid", "Create Fluid nCache Options", "Create", ("allset.ncache", {"action": 'CREATE',
                                                                                         "kind": 'FLUID'}), [],
           _run_ncache('CREATE', 'FLUID'), paths=("nCache/Create New Cache/Maya Fluid",), click_saved=False,
           missing=("Cache directory:, Cache name:, Use as prefix, Cache format:, File distribution:, One file per "
                    "object, Cache time range:, Start/end:, Evaluate every:, Save every: (Blender bakes each "
                    "simulation into its own cache over its frame range, saved with the file)",
                    "Density, Velocity, Temperature, Fuel, Color, Texture coordinates, Falloff (Mantaflow caches its "
                    "own fields)")),
    Window("a_ncache_delete", "Delete nCache Options", "Delete", ("allset.ncache", {"action": 'DELETE',
                                                                                    "kind": 'ALL'}), [],
           _run_ncache('DELETE', 'ALL'), paths=("nCache/Delete Cache",), click_saved=False,
           missing=("Files on Disk (Blender frees its baked caches; files of a disk cache stay)",)),
    Window("a_fire", "Create Fire Effect Options", "Create", ("allset.fluid_quick_smoke", {"style": 'FIRE'}), [],
           _run_quick_smoke('FIRE'), paths=("Effects/Fire",), click_saved=False,
           missing=("Object on fire:, Fire particle name:, Fire emitter type:, Fire density:, Flame start radius:, "
                    "Flame end radius:, Fire intensity:, Fire spread:, Fire speed:, Fire direction X:, Fire "
                    "direction Y:, Fire direction Z:, Fire turbulence:, Fire scale: (Blender's fire is a Mantaflow "
                    "Quick Smoke, not Maya's particle fire)",)),
    Window("a_smoke", "Create Smoke Effect Options", "Create", None, [], _run_quick_smoke('SMOKE'),
           paths=("Effects/Smoke",), click_saved=False,
           missing=("Sprite image name:, Smoke particle name:, Cycle images:, Start image:, End image:, Smoke sprite "
                    "min lifespan:, Smoke sprite max lifespan:, Smoke threshold:, Smoke opacity:, Smoke emitter "
                    "name:, Smoke emission rate:, DirectionX:, DirectionY:, DirectionZ:, Smoke emission spread:, "
                    "Smoke emission speed:, Turbulence, Smoke turbulence name:, Turbulence magnitude:, Turbulence "
                    "frequency:, Turbulence attenuation: (Blender's smoke is a Mantaflow Quick Smoke, not Maya's "
                    "sprite particles)",)),
]


# texts the windows above build from tables / loops (tools/i18n_strings.py reads I18N_TEXTS)
I18N_TEXTS = (
    'Best guess',
    'General',
    'Ignore',
    'LOD_1',
    'Periodic',
    'Preserve',
    'Standard fit',
)
