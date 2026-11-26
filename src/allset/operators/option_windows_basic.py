# SPDX-License-Identifier: GPL-3.0-or-later
"""Option windows of the basic Create / Edit / Modify / Mesh / Edit Mesh / Constrain / Key / UV / File commands:
Polygon Cube / Sphere / Cylinder / Cone / Torus / Plane, Group, Freeze / Reset Transformations, Combine, Smooth,
Extrude, Bevel, Smart Bevel, Bridge, Merge, Parent / Point / Orient Constraint, Set Key, Bake Simulation, Planar /
Automatic Mapping, New Scene and Save Scene, with the functions that run them (``_run_*``).

Entry point: ``WINDOWS`` (``option_windows`` lists these first, then the other ``option_windows_*`` modules).
Related: ``option_windows_spec`` (F / Window and the shared run helpers).
"""

import bpy
from mathutils import Vector

from ..preferences import NEW_SCENE_TIMES
from . import scene_axes
from .option_windows_spec import AXIS, UVS, F, Window, _components, _constraint, _primitive, _with_hierarchy

# --- run functions ----------------------------------------------------------------------------------

def _run_group(context, v):
    # Preserve position off: the grouped objects keep their local values under the new group (Maya: they move when
    # they had a moved parent); on (default) they stay where they are
    local = {o: o.matrix_basis.copy() for o in context.selected_objects} if not v.get("preserve", True) else {}
    res = bpy.ops.allset.group('EXEC_DEFAULT')
    grp = context.view_layer.objects.active
    if res == {'FINISHED'} and grp is not None:
        if v["group_under"] == "World" and grp.parent is not None:
            # Maya's group -world: the new group sits at the world origin (identity), its children keep their
            # world positions (parity 3305: group under World with Center pivot)
            from .parenting import parent_maya, unparent
            kids = list(grp.children)
            unparent(kids)
            grp.parent = None
            grp.matrix_parent_inverse.identity()
            grp.matrix_basis.identity()
            grp.delta_location = (0.0, 0.0, 0.0)
            context.view_layer.update()
            parent_maya(kids, grp)
            context.view_layer.update()
        if v["pivot"] == "Center":
            from .freeze import center_pivot
            center_pivot(context, [grp])
        if local:
            # Maya's group node sits at the origin of the world (Group under World) or of the parent: the
            # objects' kept local values are relative to that
            from mathutils import Matrix
            context.view_layer.update()
            base = Matrix.Identity(4) if v["group_under"] == "World" or grp.parent is None \
                else grp.parent.matrix_world
            for o, basis in local.items():
                if o.parent is grp:
                    o.matrix_world = base @ basis
    return res


def _run_combine(context, v):
    objects = [o for o in context.selected_objects if o.type == 'MESH']
    last = context.view_layer.objects.active
    point = last.matrix_world.translation.copy() if last is not None else Vector()
    res = bpy.ops.allset.combine('EXEC_DEFAULT')
    ob = context.view_layer.objects.active
    if res == {'FINISHED'} and ob is not None and v["pivot"] != "Center" and objects:
        from .pivot import match_pivot
        match_pivot(ob, point if v["pivot"] == "Last object" else Vector())
    return res


def _run_smooth(context, v):
    """Maya Smooth with the window's values: real Catmull-Clark geometry (operators/poly_smooth.py)."""
    if context.mode != 'EDIT_MESH' and not any(o.type == 'MESH' for o in context.selected_objects):
        raise RuntimeError("Select a mesh first.")
    linear = v.get("add_divisions") == "Linearly"
    # Exponentially: Division levels / Continuity / Preserve Hard edges; Linearly: its own Division levels (Maya
    # polySmooth -mth 1 -sl)
    return bpy.ops.allset.smooth('EXEC_DEFAULT', divisions=v["lin_levels"] if linear else v["levels"],
                                 method=1 if linear else 0, continuity=max(0.0, min(1.0, v.get("continuity", 1.0))),
                                 keep_hard=bool(v.get("keep_hard", False)) and not linear)


def _run_bevel(context, v):
    # Maya polyBevel3 with the window's values (allset.bevel, editable afterwards like Ctrl+B)
    fraction = v["offset_type"].startswith("Fractional")
    kw = dict(segments=v["segments"], depth=max(-1.0, min(1.0, v["depth"])), offset_as_fraction=fraction,
              chamfer=v.get("chamfer", True), world_space=v.get("offset_space", True),
              smoothing_angle=max(0.0, min(180.0, v.get("smoothing_angle", 30.0))))
    if fraction:
        kw["fraction"] = max(0.0, min(1.0, v["width"]))
    else:
        kw["offset"] = max(0.0, v["width"])
    if context.mode == 'EDIT_MESH' and tuple(context.scene.tool_settings.mesh_select_mode) == (True, False, False):
        bpy.ops.mesh.select_mode(type='EDGE')       # the window bevels edges (Maya: polyBevel3, not Chamfer)
    hard, by_angle = bool(v.get("filter_hard")), bool(v.get("filter_angle_on"))
    if not (hard or by_angle):
        return _components(context, "allset.bevel", 'EDGE', **kw)
    return _filtered_edges(context, "allset.bevel", kw, hard, by_angle, v.get("filter_angle", 30.0))


def edge_filter(bm, hard, by_angle, angle):
    """Maya's bevel filters on the selected edges: only hard edges (Filter Hard Edges) and / or only edges whose
    faces meet at ``angle`` degrees or more (Filter Edges By Angle); the other edges are deselected."""
    import math
    limit = math.radians(angle)
    for e in bm.edges:
        if not e.select:
            continue
        keep = True
        if hard and e.smooth:
            keep = False
        if by_angle and (len(e.link_faces) != 2 or e.calc_face_angle(0.0) < limit - 1e-6):
            keep = False
        if not keep:
            e.select_set(False)
    bm.select_flush_mode()


def _filtered_edges(context, op_id, kw, hard, by_angle, angle):
    import bmesh
    from .option_windows_spec import _op
    was_object = context.mode != 'EDIT_MESH'
    if was_object:
        meshes = [o for o in context.selected_objects if o.type == 'MESH']
        if not meshes:
            raise RuntimeError("Select a mesh first.")
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='EDGE')
        bpy.ops.mesh.select_all(action='SELECT')
    try:
        for ob in context.objects_in_mode_unique_data:
            if ob.type == 'MESH':
                bm = bmesh.from_edit_mesh(ob.data)
                edge_filter(bm, hard, by_angle, angle)
                bmesh.update_edit_mesh(ob.data)
        return _op(op_id, **kw)
    finally:
        if was_object:
            bpy.ops.object.mode_set(mode='OBJECT')


def _run_smart_bevel(context, v):
    # Maya 2027 polySmartBevel with the window's values (allset.smart_bevel, editable afterwards)
    # Width in scene units, kept below what the edges around the bevel allow (the kit's limit; Maya's Automatic
    # Width rule is not reproduced). Selected Edges / Hard Edges / Edges By Angle together: every edge any picks
    picks = [k for k, on in (('SELECTED', v.get("selected_edges", True)), ('HARD', v.get("hard_edges", False)),
                             ('ANGLE', v.get("angle_edges", False))) if on]
    kw = dict(width=max(0.0, v["width"]), segments=max(1, v["segments"]),
              depth=max(-1.0, min(1.0, v["depth"])), limit_width=True,
              filter=picks[0] if len(picks) == 1 else 'SELECTED',
              filter_angle=max(0.0, min(180.0, v.get("filter_angle", 30.0))),
              set_border_hard=v.get("set_border_hard", False),
              smoothing_angle=max(0.0, min(180.0, v.get("smoothing_angle", 30.0))))
    if context.mode == 'EDIT_MESH' and tuple(context.scene.tool_settings.mesh_select_mode) == (True, False, False):
        bpy.ops.mesh.select_mode(type='EDGE')       # the window bevels edges
    if len(picks) > 1:
        return _union_edges(context, kw, picks)
    if not picks:
        raise RuntimeError("Turn on Selected Edges, Hard Edges or Edges By Angle.")
    return _components(context, "allset.smart_bevel", 'EDGE', **kw)


def _union_edges(context, kw, picks):
    """Smart Bevel with more than one edge filter: the selected edges (when picked) plus every hard edge / every edge
    at the filter angle, then the bevel of that selection."""
    import bmesh
    import math
    from .option_windows_spec import _op
    was_object = context.mode != 'EDIT_MESH'
    if was_object:
        meshes = [o for o in context.selected_objects if o.type == 'MESH']
        if not meshes:
            raise RuntimeError("Select a mesh first.")
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='EDGE')
        bpy.ops.mesh.select_all(action='SELECT' if 'SELECTED' in picks else 'DESELECT')
    limit = math.radians(kw["filter_angle"])
    try:
        for ob in context.objects_in_mode_unique_data:
            if ob.type != 'MESH':
                continue
            bm = bmesh.from_edit_mesh(ob.data)
            for e in bm.edges:
                if e.select and 'SELECTED' in picks:
                    continue
                if ('HARD' in picks and not e.smooth) or ('ANGLE' in picks and len(e.link_faces) == 2
                                                         and e.calc_face_angle(0.0) >= limit - 1e-6):
                    e.select_set(True)
                elif 'SELECTED' not in picks:
                    e.select_set(False)
            bm.select_flush_mode()
            bmesh.update_edit_mesh(ob.data)
        return _op("allset.smart_bevel", **kw)
    finally:
        if was_object:
            bpy.ops.object.mode_set(mode='OBJECT')


def _run_extrude(context, v):
    def go():
        # Curve: Selected / Generated: along the curve with Taper / Twist (Maya passes them in every case; without
        # a curve they change nothing)
        return bpy.ops.allset.extrude('EXEC_DEFAULT', thickness=v["thickness"], offset=v["offset"],
                                        divisions=v["divisions"], curve=v.get("curve", "Selected").upper(),
                                        taper=v.get("taper", 1.0), twist=v.get("twist", 0.0))
    if context.mode == 'EDIT_MESH':
        return go()
    meshes = [o for o in context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select faces (or a mesh) to extrude.")
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        bpy.ops.mesh.select_mode(type='FACE')
        bpy.ops.mesh.select_all(action='SELECT')
        return go()
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')


def _run_set_key(context, v):
    return _with_hierarchy(context, v["hierarchy"] == "Below", lambda: bpy.ops.allset.set_key('EXEC_DEFAULT'))


def _run_bake(context, v):
    # Maya's bakeResults rules (operators/bake_maya.py). Keep unbaked keys = keys outside the range,
    # never constraint deletion
    return bpy.ops.allset.bake_simulation(
        'EXEC_DEFAULT', hierarchy_below=v["hierarchy"] == "Below", use_time_slider=v["time_range"] == "Time Slider",
        start=int(round(v["start"])), end=int(round(v["end"])), sample_by=max(1, int(round(v["sample_by"]))),
        keep_unbaked=bool(v["keep_unbaked"]), disable_implicit=bool(v["disable_implicit"]),
        bake_to=v.get("bake_to", "BaseAnimation"), baked_layers=v.get("baked_layers", "Keep"),
        oversampling=int(v.get("oversampling", 1)), smart=bool(v.get("smart", False)),
        fidelity=bool(v.get("fidelity", False)), tolerance=float(v.get("tolerance", 5.0)),
        sparse=bool(v.get("sparse", False)), unroll=bool(v.get("unroll", True)))


def uv_set_name(v, key="uv_set_name"):
    """The new UV set a projection window asks for (Create new UV set on), else "" (the current set)."""
    return (v.get(key) or "uvSet1").strip() if v.get("new_uv_set") else ""


def _run_uv_planar(context, v):
    # the menu operator (its polyPlanarProj node, operators/uv_projection.py) along the chosen axis
    keep = 'ON' if v.get("keep_ratio") else 'OFF'
    if v["fit"] == "Best plane" or v["project_from"] == "Camera":
        return bpy.ops.allset.uv_planar('EXEC_DEFAULT', axis='NORMAL', keep_ratio=keep, new_uv_set=uv_set_name(v))
    axis = {"X axis": 'X', "Y axis": 'Y', "Z axis": 'Z'}[v["project_from"]]
    if not any(o.type == 'MESH' for o in (context.objects_in_mode if context.mode == 'EDIT_MESH'
                                          else context.selected_objects)):
        raise RuntimeError("Select faces (or a mesh) to project.")
    return bpy.ops.allset.uv_planar('EXEC_DEFAULT', axis=axis, keep_ratio=keep, new_uv_set=uv_set_name(v))


# Spacing presets of Polygon Automatic Mapping: the percentage space of one pixel of the map (Custom = the field)
SPACING_PRESETS = {"1024 Map": 0.1, "512 Map": 0.2, "256 Map": 0.4, "128 Map": 0.8, "64 Map": 1.6, "32 Map": 3.2}


def _run_uv_auto(context, v):
    # Maya polyAutoProjection in bmesh (operators/uv_projection.auto_project); handles object mode itself.
    spacing = SPACING_PRESETS.get(str(v.get("spacing_preset", "Custom")).strip(), v["spacing"])
    return bpy.ops.allset.uv_automatic('EXEC_DEFAULT', planes=v["planes"], spacing=spacing,
                                       optimize='LESS' if v.get("optimize") == "Less distortion" else 'FEWER',
                                       new_uv_set=uv_set_name(v))


def _run_new_scene(context, v):
    values = dict(v)

    def later():
        from .. import first_start
        first_start.new_maya_scene(values)     # the Maya layout file bundled in the extension + these options
        return None
    # Maya's Save Changes prompt first (#57); never load a file inside a running operator
    #: save_prompt runs it from a timer
    from ..ui import save_prompt
    save_prompt.ask(context, later)
    return {'FINISHED'}


def incremental_backup(path, limit=0):
    """Maya Incremental save: before the scene is saved over, its previous version is copied to
    ``incrementalSave/<file name>/<name>.0001<ext>`` next to it (the next free number); with Limit incremental saves
    only the newest ``limit`` copies stay. Returns the copy's path (None: nothing saved before)."""
    import os
    import re
    import shutil
    if not path or not os.path.isfile(path):
        return None
    folder = os.path.join(os.path.dirname(path), "incrementalSave", os.path.basename(path))
    os.makedirs(folder, exist_ok=True)
    stem, ext = os.path.splitext(os.path.basename(path))
    pattern = re.compile(re.escape(stem) + r"\.(\d{4,})" + re.escape(ext) + "$")
    numbers = sorted(int(m.group(1)) for m in map(pattern.match, os.listdir(folder)) if m)
    copy = os.path.join(folder, "%s.%04d%s" % (stem, (numbers[-1] + 1) if numbers else 1, ext))
    shutil.copy2(path, copy)
    if limit > 0:
        numbers.append(int(pattern.match(os.path.basename(copy)).group(1)))
        for n in numbers[:-limit]:
            try:
                os.remove(os.path.join(folder, "%s.%04d%s" % (stem, n, ext)))
            except OSError:
                pass
    return copy


def _run_save(context, v):
    if not bpy.data.filepath:
        return bpy.ops.allset.save_scene_as('INVOKE_DEFAULT')
    if v["incremental"]:
        incremental_backup(bpy.data.filepath, v["increments"] if v.get("limit_increments") else 0)
    return bpy.ops.wm.save_mainfile('EXEC_DEFAULT', compress=v["compressed"])


# --- the windows (labels / defaults) ------------------------------

_FREEZE_RESET = lambda kind: [F("translate", f"{kind}:", "bool", True, text="Translate"),   # noqa: E731
                              F("rotate", "", "bool", True, text="Rotate"), F("scale", "", "bool", True, text="Scale")]
_CON_AXES = [F("all", "Constraint axes:", "bool", True, text="All"), F("x", "", "bool", False, text="X"),
             F("y", "", "bool", False, text="Y"), F("z", "", "bool", False, text="Z"),
             F("weight", "Weight:", "float", 1.0, lo=0.0, hi=1.0)]


def _old_con_axes(v):
    scene_axes.old_swap(v, "y", "z")


def _maya_axes(ctype):
    """``_constraint`` whose X / Y / Z check boxes are the Channel Box's axes: with the Y-up display Maya's (Y =
    Blender Z, Z = Blender Y; a constrained axis has no sign), so Y and Z trade places before the Blender
    constraint is set."""
    run = _constraint(ctype)

    def run_maya_axes(context, v):
        from .. import axis_display
        if axis_display.on():
            v = dict(v)
            for a, b in (("ty", "tz"), ("ry", "rz"), ("y", "z")):
                if a in v and b in v:
                    v[a], v[b] = v[b], v[a]
        return run(context, v)
    return run_maya_axes

WINDOWS = [
    Window("poly_cube", "Polygon Cube Options", "Create", ("allset.create", {"kind": 'CUBE'}), [
        F("width", "Width:", "length", 1.0, lo=0.0001, hi=100), F("height", "Height:", "length", 1.0, lo=0.0001, hi=100),
        F("depth", "Depth:", "length", 1.0, lo=0.0001, hi=100),
        F("width_div", "Width divisions:", "int", 1, lo=1, hi=50), F("height_div", "Height divisions:", "int", 1, lo=1, hi=50),
        F("depth_div", "Depth divisions:", "int", 1, lo=1, hi=50), AXIS, UVS], _primitive('CUBE'),
        missing=("Normalize", "Collectively / Each face separately", "Preserve aspect ratio")),
    Window("poly_sphere", "Polygon Sphere Options", "Create", ("allset.create", {"kind": 'SPHERE'}), [
        F("radius", "Radius:", "length", 1.0, lo=0.0001, hi=100), F("axis_div", "Axis divisions:", "int", 20, lo=3, hi=200),
        F("height_div", "Height divisions:", "int", 20, lo=3, hi=200), AXIS, UVS], _primitive('SPHERE'),
        missing=("Pinched / Sawtooth at poles",)),
    Window("poly_cylinder", "Polygon Cylinder Options", "Create", ("allset.create", {"kind": 'CYLINDER'}), [
        F("radius", "Radius:", "length", 1.0, lo=0.0001, hi=100), F("height", "Height:", "length", 2.0, lo=0.0001, hi=100),
        F("axis_div", "Axis divisions:", "int", 20, lo=3, hi=200), F("height_div", "Height divisions:", "int", 1, lo=1, hi=100),
        F("cap_div", "Cap divisions:", "int", 1, lo=0, hi=100), F("round_cap", "", "bool", False, text="Round cap"),
        AXIS, UVS], _primitive('CYLINDER'), missing=("Normalize", "Preserve aspect ratio")),
    Window("poly_cone", "Polygon Cone Options", "Create", ("allset.create", {"kind": 'CONE'}), [
        F("radius", "Radius:", "length", 1.0, lo=0.0001, hi=100), F("height", "Height:", "length", 2.0, lo=0.0001, hi=100),
        F("axis_div", "Axis divisions:", "int", 20, lo=3, hi=200), F("height_div", "Height divisions:", "int", 1, lo=1, hi=100),
        F("cap_div", "Cap divisions:", "int", 0, lo=0, hi=100), F("round_cap", "", "bool", False, text="Round cap"),
        AXIS, UVS], _primitive('CONE'), missing=("Normalize", "Preserve aspect ratio")),
    Window("poly_torus", "Polygon Torus Options", "Create", ("allset.create", {"kind": 'TORUS'}), [
        F("radius", "Radius:", "length", 1.0, lo=0.0001, hi=100),
        F("section_radius", "Section Radius:", "length", 0.5, lo=0.0001, hi=100),
        F("twist", "Twist:", "float", 0.0, lo=-360, hi=360),
        F("axis_div", "Axis divisions:", "int", 20, lo=3, hi=200), F("height_div", "Height divisions:", "int", 20, lo=3, hi=200),
        AXIS, UVS], _primitive('TORUS')),
    Window("poly_plane", "Polygon Plane Options", "Create", ("allset.create", {"kind": 'PLANE'}), [
        F("width", "Width:", "length", 1.0, lo=0.0001, hi=100), F("height", "Height:", "length", 1.0, lo=0.0001, hi=100),
        F("width_div", "Width divisions:", "int", 10, lo=1, hi=200), F("height_div", "Height divisions:", "int", 10, lo=1, hi=200),
        AXIS, UVS], _primitive('PLANE'), missing=("Preserve aspect ratio",)),
    Window("group", "Group Options", "Group", ("allset.group", {}), [
        F("group_under", "Group under:", "enum", "Parent", items=("Parent", "World")),
        F("pivot", "Group pivot:", "enum", "Origin", items=("Center", "Origin")),
        F("preserve", "", "bool", True, text="Preserve position")], _run_group),
    Window("freeze", "Freeze Transformations Options", "Freeze Transform", ("allset.freeze_transform", {}),
           _FREEZE_RESET("Freeze"),
           lambda c, v: bpy.ops.allset.freeze_transform('EXEC_DEFAULT', translate=v["translate"],
                                                          rotate=v["rotate"], scale=v["scale"]),
           missing=("Joint orient", "Lock normals", "Preserve normals")),
    Window("reset", "Reset Transformations Options", "Reset Transform", ("allset.reset_transform", {}),
           _FREEZE_RESET("Reset"),
           lambda c, v: bpy.ops.allset.reset_transform('EXEC_DEFAULT', translate=v["translate"],
                                                         rotate=v["rotate"], scale=v["scale"])),
    Window("combine", "Combine Options", "Combine", ("allset.combine", {}), [
        F("pivot", "Pivot Position:", "enum", "Center", items=("Center", "Last object", "World origin"))],
        _run_combine, missing=("Merge UV Sets", "Combine Skinning")),
    Window("smooth", "Smooth Options", "Smooth", None, [
        F("add_divisions", "Add divisions:", "enum", "Exponentially", items=("Exponentially", "Linearly")),
        F("levels", "Division levels:", "int", 1, lo=0, hi=6),
        F("continuity", "Continuity:", "float", 1.0, lo=0.0, hi=1.0),
        F("keep_hard", "", "bool", False, text="Hard edges"),
        F("lin_levels", "Division levels:", "int", 1, lo=0, hi=6)], _run_smooth,
        # the kit smooths with OpenSubdiv's default rules (sharp edges and corners, geometry / selection borders kept)
        paths=("Mesh/Smooth",),
        enabled=lambda values, name: (name != "lin_levels") == (values["add_divisions"] == "Exponentially"),
        missing=("Subdivision type: Maya Catmull-Clark", "Vertex Boundary: Sharp edges",
                 "UV Boundary Smoothing", "Propagate UV Corners", "Smooth Triangles", "Crease Method: Chaikin",
                 "Boundary rules", "Smooth UVs: off", "Propagate Edge Hardness", "Map borders",
                 "Geometry borders / Selection borders: off", "Tessellation", "Divisions per face", "Push strength",
                 "Roundness")),
    Window("extrude", "Extrude Face Options", "Extrude", ("allset.extrude", {}), [
        F("divisions", "Divisions:", "int", 1, lo=1, hi=50), F("offset", "Offset:", "float", 0.0),
        F("thickness", "Thickness:", "float", 0.0),
        F("curve", "Curve:", "enum", "Selected", items=("None", "Selected", "Generated")),
        F("taper", "Taper:", "float", 1.0, lo=0.0, hi=15.0), F("twist", "Twist:", "float", 0.0, lo=-180.0, hi=180.0)],
        _run_extrude, missing=("Smoothing angle",),
        enabled=lambda values, name: name not in ("taper", "twist") or values["curve"] != "None"),
    Window("bevel", "Bevel Options", "Bevel", None, [
        F("offset_type", "Offset type:", "enum", "Fractional (prevents inside out bevels)",
          items=("Fractional (prevents inside out bevels)", "Absolute")),
        F("offset_space", "Offset space:", "bool", True, text="World (Ignore scaling on object)"),
        F("width", "Width:", "float", 0.5, lo=0.0, hi=1.0), F("segments", "Segments:", "int", 1, lo=1, hi=50),
        F("depth", "Depth:", "float", 1.0, lo=-1.0, hi=1.0), F("chamfer", "Chamfer:", "bool", True, text="Chamfer"),
        F("smoothing_angle", "Smoothing Angle:", "float", 30.0, lo=0.0, hi=180.0),
        F("filter_hard", "", "bool", False, text="Filter Hard Edges"),
        F("filter_angle_on", "", "bool", False, text="Filter Edges By Angle"),
        F("filter_angle", "Filter Edge Angle:", "float", 30.0, lo=0.0, hi=180.0)],
        _run_bevel,
        enabled=lambda values, name: name != "filter_angle" or values["filter_angle_on"],
        paths=("Edit Mesh/Bevel",), missing=("Mitering / Miter Along", "Automatically fit bevel to object",
                                             "Roundness (Radial mitering)")),
    Window("smart_bevel", "Smart Bevel Options", "Smart Bevel", None, [
        F("width", "Width", "float", 0.2, lo=0.0), F("segments", "Segments", "int", 1, lo=1, hi=50),
        F("depth", "Depth", "float", 0.5, lo=-1.0, hi=1.0),
        F("selected_edges", "", "bool", True, text="Selected Edges"),
        F("hard_edges", "", "bool", False, text="Hard Edges"),
        F("angle_edges", "", "bool", False, text="Edges By Angle"),
        F("filter_angle", "Filter Angle", "float", 30.0, lo=0.0, hi=180.0),
        F("set_border_hard", "", "bool", False, text="Set Border Edges To Hard"),
        F("smoothing_angle", "Smoothing Angle", "float", 30.0, lo=0.0, hi=180.0)],
        _run_smart_bevel,
        enabled=lambda values, name: name != "filter_angle" or values["angle_edges"],
        paths=("Edit Mesh/Smart Bevel",),
        missing=("Automatic Width (the kit bevels with Width, kept below what the mesh allows)",
                 "Remove Isolated Arcs", "Cutback Relaxation")),
    # Maya's fields in Maya's order; Bridge Offset, the path curve and the taper curve are the node's (Attribute
    # Editor / Channel Box INPUTS: ui/bridge_editor.py), as in Maya
    Window("bridge", "Bridge Options", "Bridge", None, [
        F("curve_type", "Bridge type:", "enum", "Linear path",
          items=("Linear path", "Smooth path", "Smooth path + curve")),
        F("direction", "Direction:", "enum", "Automatic", items=("Automatic", "Custom")),
        F("source_direction", "Source:", "enum", "+", items=("+", "-")),
        F("target_direction", "Target:", "enum", "+", items=("+", "-")),
        F("twist_angle", "Twist:", "float", 0, lo=-360, hi=360), F("taper", "Taper:", "float", 1, lo=0, hi=3),
        F("divisions", "Divisions:", "int", 0, lo=0, hi=100),     # GUI Maya 2027.3 option default (parity/ui)
        F("smoothing_angle", "Smoothing angle:", "float", 30, lo=0, hi=180)],
        lambda c, v: _components(c, "allset.bridge", 'EDGE', divisions=v["divisions"],
                                 curve_type=("Linear path", "Smooth path", "Smooth path + curve").index(v["curve_type"]),
                                 twist_angle=v["twist_angle"], taper=v["taper"],
                                 # values saved before the Maya 2027 labels: Manual / Opposite normal
                                 direction=int(v['direction'] in ('Custom', 'Manual')),
                                 source_direction=int(v['source_direction'] in ('-', 'Opposite normal')),
                                 target_direction=int(v['target_direction'] in ('-', 'Opposite normal')),
                                 smoothing_angle=v['smoothing_angle']),
        paths=("Edit Mesh/Bridge",),
        enabled=lambda values, name: ((name not in {"twist_angle", "taper"} or values["curve_type"] != "Linear path")
                                      and (name not in {'source_direction', 'target_direction'}
                                           or values['direction'] in ('Custom', 'Manual')))),
    Window("merge", "Merge Vertices Options", "Merge", None, [
        F("threshold", "Threshold:", "length", 0.01, lo=0.0, hi=1.0),
        F("always_two", "", "bool", True, text="Always merge for two vertices")],
        lambda c, v: _components(c, "allset.merge", 'VERT', threshold=v["threshold"], always_two=v["always_two"]),
        paths=("Edit Mesh/Merge",)),
    Window("parent_constraint", "Parent Constraint Options", "Add", ("allset.constrain", {"type": 'CHILD_OF'}), [
        F("maintain_offset", "Maintain offset:", "bool", True),
        F("all_t", "Translate:", "bool", True, text="All"), F("tx", "", "bool", False, text="X"),
        F("ty", "", "bool", False, text="Y"), F("tz", "", "bool", False, text="Z"),
        F("all_r", "Rotate:", "bool", True, text="All"), F("rx", "", "bool", False, text="X"),
        F("ry", "", "bool", False, text="Y"), F("rz", "", "bool", False, text="Z"),
        F("weight", "Weight:", "float", 1.0, lo=0.0, hi=1.0)], _maya_axes('CHILD_OF'),
        missing=("Decompose near object", "Animation Layer", "Set layer to override"),
        old_axes=lambda v: (scene_axes.old_swap(v, "ty", "tz"), scene_axes.old_swap(v, "ry", "rz"))),
    Window("point_constraint", "Point Constraint Options", "Add", ("allset.constrain", {"type": 'COPY_LOCATION'}),
           [F("maintain_offset", "Maintain offset:", "bool", False)] + _CON_AXES, _maya_axes('COPY_LOCATION'),
           missing=("Offset", "Animation Layer", "Set layer to override"), old_axes=_old_con_axes),
    Window("orient_constraint", "Orient Constraint Options", "Add", ("allset.constrain", {"type": 'COPY_ROTATION'}),
           [F("maintain_offset", "Maintain offset:", "bool", False)] + _CON_AXES, _maya_axes('COPY_ROTATION'),
           missing=("Offset", "Animation Layer", "Set layer to override"), old_axes=_old_con_axes),
    # Set Key Options: operators/option_windows_uifix_b.py (with Set Breakdown Options)
    Window("bake_simulation", "Bake Simulation Options", "Bake", ("allset.bake_simulation", {}), [
        F("hierarchy", "Hierarchy:", "enum", "Selected", items=("Selected", "Below")),
        F("time_range", "Time range:", "enum", "Time Slider", items=("Time Slider", "Start/End")),
        F("start", "Start time:", "float", 0.0), F("end", "End time:", "float", 10.0),
        # alayer lane: Bake To / Baked layers / Oversampling / Smart Bake / Sparse / Unroll (GUI Maya 2027.3 order)
        F("bake_to", "Bake To:", "enum", "BaseAnimation", items=("BaseAnimation", "New Layer")),
        F("baked_layers", "Baked layers:", "enum", "Keep", items=("Keep", "Remove Attributes", "Clear Animation")),
        F("sample_by", "Sample by:", "float", 1.0, lo=1.0, hi=100.0),
        F("oversampling", "Oversampling Rate:", "int", 1, lo=1, hi=100),
        F("smart", "Smart Bake:", "bool", False),
        F("fidelity", "Increase Fidelity:", "bool", False),
        F("tolerance", "Fidelity Keys Tolerance:", "float", 5.0, lo=0.0, hi=100.0),
        F("keep_unbaked", "Keep unbaked keys:", "bool", True),
        F("sparse", "Sparse curve bake:", "bool", False),
        F("disable_implicit", "Disable implicit control:", "bool", True),
        F("unroll", "Unroll Rotation:", "bool", True)], _run_bake,
        enabled=lambda values, name: ((name not in ("start", "end") or values["time_range"] == "Start/End")
                                      and (name not in ("fidelity", "tolerance") or values["smart"])
                                      and (name != "tolerance" or values["fidelity"])),
        missing=("Channels: From Channel Box", "Driven channels", "Control points", "Shapes (shape key curves are not baked)",
                 "Run simulation (no Maya solvers)", "Evaluation mode (Blender has one evaluation)",
                 "Pause viewport update")),
    Window("uv_planar", "Planar Mapping Options", "Project", ("allset.uv_planar", {}), [
        F("fit", "Fit projection to:", "enum", "Bounding box", items=("Best plane", "Bounding box")),
        F("project_from", "Project from:", "enum", "X axis", items=("X axis", "Y axis", "Z axis", "Camera")),
        F("keep_ratio", "", "bool", False, text="Keep image width/height ratio"),
        F("new_uv_set", "", "bool", False, text="Create new UV Set"),
        F("uv_set_name", "UV Set name:", "string", "uvSet1")],
        _run_uv_planar, paths=("UV/Planar",),
        enabled=lambda values, name: name != "uv_set_name" or values["new_uv_set"],
        missing=("Insert projection before deformers (Blender keeps no deformer history)",)),
    Window("uv_automatic", "Polygon Automatic Mapping Options", "Project", ("allset.uv_automatic", {}), [
        F("planes", "Planes:", "enum", "6", items=("3", "4", "5", "6", "8", "12")),
        F("optimize", "Optimize for:", "enum", "Fewer pieces", items=("Less distortion", "Fewer pieces")),
        F("spacing_preset", "Spacing presets:", "enum", "512 Map",
          items=("Custom", "1024 Map", "512 Map", "256 Map", "128 Map", "64 Map", "32 Map")),
        F("spacing", "Percentage space:", "float", 0.2, lo=0.0, hi=5.0),
        F("new_uv_set", "", "bool", False, text="Create new UV set"),
        F("uv_set_name", "UV set name:", "string", "uvSet1")], _run_uv_auto, paths=("UV/Automatic",),
        enabled=lambda values, name: ((name != "uv_set_name" or values["new_uv_set"])
                                      and (name != "spacing" or values["spacing_preset"] == "Custom")),
        missing=("Insert projection before deformers", "Load projection / Projection object / Project both directions",
                 "Shell layout: Overlap / Along U / Tile", "Scale mode: None / Stretch to square",
                 "Shell stacking: Shape")),
    Window("new_scene", "New Scene Options", "New", None, [
        F("keep_units", "", "bool", False, text="Do not reset working units"),
        F("linear", "Linear:", "enum", "centimeter", items=("millimeter", "centimeter", "meter", "inch", "foot", "yard")),
        F("angular", "Angular:", "enum", "degrees", items=("degrees", "radians")),
        F("fps", "Time:", "enum", "24 fps", items=NEW_SCENE_TIMES),
        F("play", "Playback start/end:", "int2", (1, 120), lo=-100000),
        F("anim", "Animation start/end:", "int2", (1, 200), lo=-100000)],
        _run_new_scene, paths=("File/New Scene",), pref_fields={"fps": "new_scene_time"},
        missing=("Enable default scene / Default scene", "Show the Compass below the ViewCube", "Angle of North",
                 "Color Management enabled (Blender's colour management is always on)")),
    Window("save_scene", "Save Scene Options", "Save Scene", None, [
        F("incremental", "", "bool", False, text="Incremental save"),
        F("limit_increments", "", "bool", False, text="Limit incremental saves"),
        F("increments", "Number of increments:", "int", 20, lo=1, hi=100),
        F("compressed", "", "bool", False, text="Compressed save")], _run_save, paths=("File/Save Scene",),
        enabled=lambda values, name: ((name != "limit_increments" or values["incremental"])
                                      and (name != "increments" or (values["incremental"]
                                                                    and values["limit_increments"]))),
        missing=("Preserve name during compression (a compressed .blend keeps its name)",
                 "Save Thumbnail/Playblast", "USD edits")),
]
