# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uifix lane (modeling option windows); same spec as operators/option_windows_spec.py.
Titles, labels, order, defaults and choices follow GUI Maya 2027.3 (parity/ui recordings). Each field drives the
command; Maya fields Blender / the kit has no equivalent for are the greyed "Not in Blender" lines (``missing``).

Windows: UV > Normal-Based / Cylindrical / Spherical / Camera-based, Mesh > Booleans (8), Reduce, Unsmooth, Mirror,
Quadrangulate, Edit Mesh > Add Divisions / Average Vertices / Edit Edge Flow / Wedge / Chamfer Vertices / Duplicate /
Extract, Mesh Display > Reverse, Create > Lights (Point / Directional / Spot / Area) and Cameras (Camera, Camera and
Aim, Camera Aim and Up), Curves > Insert Knot / Offset Curve, Modify > Align Objects."""

import json
import math

import bmesh
import bpy

from .option_windows import F, Window  # noqa: F401
from .option_windows_basic import uv_set_name


# --- helpers ---------------------------------------------------------------------------------------------------

def _mesh_objects(context):
    if context.mode == 'EDIT_MESH':
        return [o for o in context.objects_in_mode_unique_data if o.type == 'MESH']
    return [o for o in context.selected_objects if o.type == 'MESH']


def _keep_original(context):
    """Maya Keep original: the command works on copies of the selected meshes; the originals stay as they were
    (hidden by nothing, deselected). Object mode only (from edit mode the command edits the mesh itself)."""
    if context.mode != 'OBJECT':
        return
    meshes = [o for o in context.selected_objects if o.type == 'MESH']
    if not meshes:
        return
    bpy.ops.object.select_all(action='DESELECT')
    copies = []
    for ob in meshes:
        dup = ob.copy()
        dup.data = ob.data.copy()
        for coll in ob.users_collection:
            coll.objects.link(dup)
        copies.append(dup)
    for dup in copies:
        dup.select_set(True)
    context.view_layer.objects.active = copies[-1]


def _uv_set_fields():
    return [F("new_uv_set", "", "bool", False, text="Create new UV Set"),
            F("uv_set_name", "UV Set name:", "string", "uvSet1")]


def _uv_set_enabled(values, name):
    return name != "uv_set_name" or values["new_uv_set"]


_DEFORMERS = "Insert projection before deformers (Blender keeps no deformer history)"


# --- UV ------------------------------------------------------------------------------------------------------

def _run_normal_based(context, v):
    # Maya UV > Normal-Based: a planar projection on the plane of the faces' average normal (allset.uv_planar NORMAL)
    return bpy.ops.allset.uv_planar('EXEC_DEFAULT', axis='NORMAL', keep_ratio='ON' if v["keep_ratio"] else 'OFF',
                                    new_uv_set=uv_set_name(v))


def _run_round(op_name):
    def run(context, v):
        return getattr(bpy.ops.allset, op_name)('EXEC_DEFAULT', new_uv_set=uv_set_name(v))
    return run


def _run_camera_uvs(context, v):
    from . import uv_projection
    from ..marking.modal import run_action
    from ..ui import menu_map
    uv_projection.new_uv_set(context, uv_set_name(v))
    run_action(context, menu_map.MAP["UV/Camera-based"], path="UV/Camera-based")
    return {'FINISHED'}


# --- Mesh ----------------------------------------------------------------------------------------------------

_BOOLEANS = (("Union", 'UNION'), ("Difference (A - B)", 'DIFFERENCE'), ("Difference (B - A)", 'DIFFERENCE_BA'),
             ("Intersection", 'INTERSECT'), ("Slice", 'SLICE'), ("Hole Punch", 'HOLE_PUNCH'), ("Cut Out", 'CUT_OUT'),
             ("Split Edges", 'SPLIT_EDGES'))
_BOOLEAN_MISSING = (
    "Tag intersection components", "Interactive update / Operation for new inputs (the kit's boolean is applied: "
    "no live node to add inputs to)", "Input object display", "Geometry Mode: Mesh / Legacy Mesh / Volume, Voxel Size",
    "Intersection classification")


def _boolean(label, op):
    def run(context, v):
        return bpy.ops.allset.boolean('EXEC_DEFAULT', operation=op)
    title = "%s Operation Options" % label.replace("A - B", "A - B").replace("Split Edges", "Split Edges")
    return Window("boolean_" + op.lower(), title, "Apply and Close", None, [], run,
                  paths=("Mesh/Booleans/" + label,), missing=_BOOLEAN_MISSING)


def _run_reduce(context, v):
    if v["keep_original"]:
        _keep_original(context)
    return bpy.ops.allset.reduce('EXEC_DEFAULT', percentage=max(0.0, min(100.0, v["percentage"])))


def _run_unsmooth(context, v):
    if v["keep_original"]:
        _keep_original(context)
    return bpy.ops.allset.unsmooth('EXEC_DEFAULT', division_levels=max(1, min(4, v["levels"])))


def _run_mirror(context, v):
    border = v["border"]
    return bpy.ops.allset.mirror('EXEC_DEFAULT', cut=v["cut"],
                                 position={"Bounding box": 'BOUNDING_BOX', "Object": 'OBJECT'}.get(v["position"], 'WORLD'),
                                 offset=v["offset"], axis=v["axis"],
                                 direction='POSITIVE' if v["direction"] == "+" else 'NEGATIVE',
                                 combine=v["combine"], merge=border == "Merge border vertices",
                                 bridge=border == "Bridge border edges",
                                 auto_threshold=v["threshold_mode"] == "Automatic", threshold=v["threshold"])


def _run_quadrangulate(context, v):
    props = {"face_threshold": math.radians(max(0.0, min(180.0, v["angle"]))), "shape_threshold": math.radians(180.0),
             "materials": v["face_groups"], "sharp": v["hard_edges"], "uvs": v["texture_border"]}
    from .option_windows_spec import _components
    return _components(context, "allset.noted", 'FACE', op="mesh.tris_convert_to_quads", node="polyQuad",
                       props=json.dumps(props))


# --- Edit Mesh -----------------------------------------------------------------------------------------------

def _edit(context, op_id, select_mode, **kw):
    from .option_windows_spec import _components
    return _components(context, op_id, select_mode, **kw)


def _offset_faces(objects, offset):
    """polyChipOff -offset: the selected faces' vertices move along their (average) normals by ``offset``."""
    if abs(offset) < 1e-12:
        return
    for ob in objects:
        bm = bmesh.from_edit_mesh(ob.data)
        verts = {v for f in bm.faces if f.select for v in f.verts}
        for vert in verts:
            vert.co += vert.normal * offset
        bmesh.update_edit_mesh(ob.data)


def _chip_off(duplicate):
    """Maya Edit Mesh > Duplicate / Extract (polyChipOff): the selected faces copied (Duplicate) or cut off
    (Extract), moved by Offset along their normals, and with Separate on made objects of their own."""
    def run(context, v):
        was_object = context.mode != 'EDIT_MESH'
        meshes = _mesh_objects(context)
        if not meshes:
            raise RuntimeError("polyChipOff works only on polygonal faces.")
        if was_object:
            if context.view_layer.objects.active not in meshes:
                context.view_layer.objects.active = meshes[0]
            bpy.ops.object.mode_set(mode='EDIT')
            bpy.ops.mesh.select_mode(type='FACE')
            bpy.ops.mesh.select_all(action='SELECT')
        try:
            objects = _mesh_objects(context)
            if not any(f.select for ob in objects for f in bmesh.from_edit_mesh(ob.data).faces):
                raise RuntimeError("polyChipOff works only on polygonal faces.")
            if duplicate:
                bpy.ops.mesh.duplicate()
            else:
                bpy.ops.mesh.split()
            _offset_faces(objects, v["offset"] * _unit(context))
            if v["separate"]:
                bpy.ops.mesh.separate(type='SELECTED')
        finally:
            if was_object:
                bpy.ops.object.mode_set(mode='OBJECT')
        return {'FINISHED'}
    return run


def _unit(context):
    from . import units
    return units.maya_unit(context.scene)


def _run_chamfer(context, v):
    """Maya Chamfer Vertex: a face where each selected vertex was, Width of each edge in; Remove the face after
    chamfer deletes that face (a hole)."""
    was_object = context.mode != 'EDIT_MESH'
    meshes = _mesh_objects(context)
    if not meshes:
        raise RuntimeError("Select vertices to chamfer.")
    if was_object:
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='VERT')
        bpy.ops.mesh.select_all(action='SELECT')
    try:
        done = 0
        for ob in _mesh_objects(context):
            bm = bmesh.from_edit_mesh(ob.data)
            verts = [x for x in bm.verts if x.select]
            if not verts:
                continue
            ret = bmesh.ops.bevel(bm, geom=verts, offset=max(0.0, min(1.0, v["width"])) * 100.0,
                                  offset_type='PERCENT', segments=1, profile=0.5, affect='VERTICES',
                                  clamp_overlap=False)
            if v["remove_face"]:
                bmesh.ops.delete(bm, geom=list(ret.get("faces", ())), context='FACES_ONLY')
            bmesh.update_edit_mesh(ob.data)
            done += 1
        if not done:
            raise RuntimeError("Select vertices to chamfer.")
    finally:
        if was_object:
            bpy.ops.object.mode_set(mode='OBJECT')
    return {'FINISHED'}


# --- Mesh Display ------------------------------------------------------------------------------------------

def _run_reverse(context, v):
    """Maya Reverse (polyNormal): Selected faces / Selected faces, then extract (cut off from their neighbours) /
    All faces in the shell (every face connected to the selection)."""
    was_object = context.mode != 'EDIT_MESH'
    meshes = _mesh_objects(context)
    if not meshes:
        raise RuntimeError("Select faces (or a mesh) to reverse.")
    if was_object:
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='FACE')
        bpy.ops.mesh.select_all(action='SELECT')
    try:
        if v["on"] == "All faces in the shell":
            bpy.ops.mesh.select_linked(delimit=set())
        bpy.ops.mesh.flip_normals()
        if v["on"] == "Selected faces, then extract":
            bpy.ops.mesh.split()
    finally:
        if was_object:
            bpy.ops.object.mode_set(mode='OBJECT')
    return {'FINISHED'}


# --- Create > Lights / Cameras -------------------------------------------------------------------------------

def _light(kind, spot=False):
    def run(context, v):
        res = bpy.ops.allset.create('EXEC_DEFAULT', kind=kind)
        ob = context.view_layer.objects.active
        if res == {'FINISHED'} and ob is not None and ob.type == 'LIGHT':
            ob.data.energy = v["intensity"]          # a light's intensity = Blender's Power as is (cmds_shim)
            ob.data.use_shadow = bool(v["shadows"])
            if spot:
                from .lights import set_cone_penumbra
                set_cone_penumbra(ob.data, cone=v["cone"], penumbra=v["penumbra"])
        return res
    return run


def _light_fields(spot=False, decay=True):
    out = [F("intensity", "Intensity:", "float", 1.0, lo=0.0, hi=10.0)]
    if spot:
        out += [F("cone", "Cone angle:", "float", 40.0, lo=0.006, hi=179.994),
                F("penumbra", "Penumbra angle:", "float", 0.0, lo=-10.0, hi=10.0)]
    out.append(F("shadows", "", "bool", False, text="Cast shadows"))
    return out


def _light_missing(spot=False, decay=True, placement=True):
    out = []
    if spot:
        out.append("Dropoff (Blender's spot has a soft edge only: Penumbra)")
    if decay:
        out.append("Decay rate: None / Linear / Cubic (Blender's lights always fall off with the square)")
    if placement:
        out.append("Interactive placement")
    return tuple(out)


_FILM_FITS = ("Horizontal", "Vertical", "Fill", "Overscan")


def _camera(kind):
    def run(context, v):
        res = bpy.ops.allset.create('EXEC_DEFAULT', kind=kind)
        ob = context.view_layer.objects.active
        cam = ob if ob is not None and ob.type == 'CAMERA' else next(
            (o for o in (ob.children if ob is not None else ()) if o.type == 'CAMERA'), None)
        if res != {'FINISHED'} or cam is None:
            return res
        _camera_values(context, cam, v)
        return res
    return run


def _camera_values(context, cam, v):
    """The Create Camera Options values on the new camera, through the kit's maya.cmds look-alike (setAttr on the
    camera shape: the same conversions as a script)."""
    from ..command_line import cmds_shim
    shape = (cmds_shim.listRelatives(cam.name, shapes=True) or [cam.name])[0]
    for attr, key in (("centerOfInterest", "coi"), ("focalLength", "focal"), ("lensSqueezeRatio", "squeeze"),
                      ("cameraScale", "scale"), ("horizontalFilmAperture", "hfa"), ("verticalFilmAperture", "vfa"),
                      ("horizontalFilmOffset", "hfo"), ("verticalFilmOffset", "vfo"), ("filmFitOffset", "ffo"),
                      ("overscan", "overscan"), ("shutterAngle", "shutter"), ("nearClipPlane", "near"),
                      ("farClipPlane", "far"), ("orthographicWidth", "ortho_width"), ("horizontalPan", "hpan"),
                      ("verticalPan", "vpan"), ("zoom", "zoom")):
        _set(cmds_shim, shape, attr, v[key])
    _set(cmds_shim, shape, "filmFit", _FILM_FITS.index(v["film_fit"]))
    _set(cmds_shim, shape, "orthographic", bool(v["ortho"]))
    _set(cmds_shim, shape, "panZoomEnabled", bool(v["pan_zoom"]))


def _set(cmds_shim, shape, attr, value):
    try:
        current = cmds_shim.getAttr(shape + "." + attr)
    except (RuntimeError, ValueError, TypeError, KeyError):
        return
    if isinstance(current, (list, tuple)) or current == value:
        return
    try:
        cmds_shim.setAttr(shape + "." + attr, value)
    except (RuntimeError, ValueError, TypeError, KeyError):
        pass


def _camera_fields():
    return [
        F("coi", "Center of interest:", "float", 5.0, lo=0.0, hi=1000.0),
        F("focal", "Focal length:", "float", 35.0, lo=2.5, hi=3500.0),
        F("squeeze", "Lens squeeze ratio:", "float", 1.0, lo=0.0, hi=10.0),
        F("scale", "Camera scale:", "float", 1.0, lo=0.0, hi=10.0),
        F("hfa", "Horizontal film aperture:", "float", 1.4173, lo=0.001, hi=10.0),
        F("vfa", "Vertical film aperture:", "float", 0.9449, lo=0.001, hi=10.0),
        F("hfo", "Horizontal film offset:", "float", 0.0, lo=-2.0, hi=2.0),
        F("vfo", "Vertical film offset:", "float", 0.0, lo=-2.0, hi=2.0),
        F("film_fit", "Film fit:", "enum", "Fill", items=_FILM_FITS),
        F("ffo", "Film fit offset:", "float", 0.0, lo=-2.0, hi=2.0),
        F("overscan", "Overscan:", "float", 1.0, lo=0.0, hi=10.0),
        F("shutter", "Shutter angle:", "float", 144.0, lo=1.0, hi=360.0),
        F("near", "Near clip plane:", "float", 0.1, lo=0.0, hi=10000.0),
        F("far", "Far clip plane:", "float", 10000.0, lo=0.0, hi=1.0e7),
        F("ortho", "", "bool", False, text="Orthographic"),
        F("ortho_width", "Orthographic width:", "float", 30.0, lo=0.0, hi=10000.0),
        F("pan_zoom", "", "bool", False, text="Pan/Zoom enabled"),
        F("hpan", "Horizontal pan:", "float", 0.0, lo=-10.0, hi=10.0),
        F("vpan", "Vertical pan:", "float", 0.0, lo=-10.0, hi=10.0),
        F("zoom", "Zoom:", "float", 1.0, lo=0.001, hi=10.0),
    ]


def _camera_window(key, title, kind, path):
    return Window(key, title, "Create", None, _camera_fields(), _camera(kind), paths=(path,), width=480,
                  enabled=lambda values, name: ((name != "ortho_width" or values["ortho"])
                                                and (name not in ("hpan", "vpan", "zoom") or values["pan_zoom"])))


# --- Curves / Modify -----------------------------------------------------------------------------------------

def _run_insert_knot(context, v):
    return bpy.ops.allset.curve_insert_knot('EXEC_DEFAULT', location=v["location"], mode=v["mode"],
                                            number=max(1, v["number"]), keep_original=v["keep_original"])


def _run_extend_curve(context, v):
    # through the kit's maya.cmds look-alike (extendCurve, Maya's flags) on the selected curves
    from ..command_line import cmds_shim
    curves = [o.name for o in context.selected_objects if o.type == 'CURVE']
    if not curves:
        raise RuntimeError("Select curves to extend.")
    cmds_shim.extendCurve(*curves, distance=v["distance"],
                          extensionType=("Linear", "Circular", "Extrapolate").index(v["type"]),
                          start={"Start": 1, "End": 0, "Both": 2}[v["at"]], replaceOriginal=not v["keep_original"])
    return {'FINISHED'}


def _run_offset_curve(context, v):
    return bpy.ops.allset.offset_curve('EXEC_DEFAULT', distance=v["distance"])


def _run_align_objects(context, v):
    # Maya performAlignObjects: align -x/-y/-z <mode> [-atl] (the look-alike: World X / Y / Z are Maya's axes, Dist /
    # Stack spread / stack the boxes, Align to Last selected object lines the others up on the last one)
    if v.get("mode") in ("Min", "Mid", "Max", "Dist", "Stack") and v.get("align_to") is not None:
        from ..command_line import cmds_shim
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        if len(context.selected_objects) < 2:
            raise RuntimeError("Select two or more objects")
        kw = {ax: v["mode"].lower() for ax in "xyz" if v[ax]}
        if kw:
            cmds_shim.align(alignToLead=v["align_to"] == "Last selected object", **kw)
        return {'FINISHED'}
    # World X / Y / Z are Maya's axes: with the Y-up display Maya's Y is the scene's Z (up)
    from .. import axis_display
    y, z = (v["z"], v["y"]) if axis_display.on() else (v["y"], v["z"])
    return bpy.ops.allset.align_objects('EXEC_DEFAULT', mode={"Min": 'MIN', "Max": 'MAX'}.get(v["mode"], 'MID'),
                                        axis_x=v["x"], axis_y=y, axis_z=z)


WINDOWS = [
    # UV > Normal-Based: its own window (Maya's buttons: Apply and Close / Apply / Close)
    Window("uv_normal_based", "Normal Based Projection Options", "Apply and Close", None, [
        F("keep_ratio", "", "bool", True, text="Keep Ratio"),
        F("new_uv_set", "", "bool", False, text="Create new UV set"),
        F("uv_set_name", "UV Set name:", "string", "uvSet")], _run_normal_based, paths=("UV/Normal-Based",),
        enabled=_uv_set_enabled, missing=(_DEFORMERS,)),
    Window("uv_cylindrical", "Cylindrical Mapping Options", "Project", None, _uv_set_fields(),
           _run_round("uv_cylindrical"), paths=("UV/Cylindrical",), enabled=_uv_set_enabled, missing=(_DEFORMERS,)),
    Window("uv_spherical", "Spherical Mapping Options", "Project", None, _uv_set_fields(),
           _run_round("uv_spherical"), paths=("UV/Spherical",), enabled=_uv_set_enabled, missing=(_DEFORMERS,)),
    Window("uv_camera_based", "Create UVs Based On Camera Options", "Apply and Close", None, _uv_set_fields(),
           _run_camera_uvs, paths=("UV/Camera-based",), enabled=_uv_set_enabled),

    # Mesh > Booleans: Maya's windows set the live boolean node's options; the kit's boolean is applied at once
    *[_boolean(label, op) for label, op in _BOOLEANS],
    Window("reduce", "Reduce Options", "Reduce", None, [
        F("keep_original", "", "bool", False, text="Keep original"),
        F("percentage", "Percentage", "float", 50.0, lo=0.0, hi=100.0)], _run_reduce, paths=("Mesh/Reduce",),
        missing=("Reduction method: Vertex limit / Triangle limit (Percentage only)", "Preserve quads", "Sharpness",
                 "Symmetry type / Symmetry tolerance / Symmetry plane",
                 "Mesh borders / UV borders / Color borders / Material borders / Hard edges / Crease edges (weights)")),
    Window("unsmooth", "Unsmooth Options", "Unsmooth", None, [
        F("keep_original", "", "bool", False, text="Keep original"),
        F("levels", "Division levels:", "int", 1, lo=1, hi=4)], _run_unsmooth, paths=("Mesh/Unsmooth",)),
    Window("mirror", "Mirror Options", "Mirror", None, [
        F("cut", "Cut Geometry:", "bool", True),
        F("position", "Mirror Axis Position:", "enum", "World", items=("Bounding box", "Object", "World")),
        F("offset", "Offset:", "float", 0.0, lo=-100.0, hi=100.0),
        F("axis", "Mirror Axis:", "enum", "X", items=("X", "Y", "Z")),
        F("direction", "Mirror Direction:", "enum", "-", items=("+", "-")),
        F("combine", "Combine with Original:", "bool", True),
        F("border", "Border:", "enum", "Merge border vertices",
          items=("Merge border vertices", "Bridge border edges", "Do not merge borders")),
        F("threshold_mode", "Merge Threshold:", "enum", "Automatic", items=("Automatic", "Custom:")),
        F("threshold", "", "float", 0.001, lo=0.0, hi=10.0)], _run_mirror, paths=("Mesh/Mirror",),
        enabled=lambda values, name: name != "threshold" or values["threshold_mode"] != "Automatic",
        missing=("Geometry Type: Instance / Flip (Copy only)", "Smoothing Angle (the kit keeps the mesh's normals)",
                 "Flip UVs / Direction: Local U / Local V / World U / World V")),
    Window("quadrangulate", "Quadrangulate Face Options", "Quadrangulate", None, [
        F("angle", "Angle threshold:", "float", 30.0, lo=0.0, hi=180.0),
        F("face_groups", "", "bool", True, text="Keep face group border"),
        F("hard_edges", "", "bool", True, text="Keep hard edges"),
        F("texture_border", "", "bool", True, text="Keep texture border")], _run_quadrangulate,
        paths=("Mesh/Quadrangulate",),
        missing=("World space coordinates (Blender compares the faces' own angles)",)),

    # Edit Mesh
    Window("add_divisions", "Add Divisions to Edge Options", "Add Divisions", None, [
        F("levels", "Division levels:", "int", 1, lo=1, hi=10)],
        lambda c, v: _edit(c, "allset.subdivide", 'EDGE', divisions=max(1, v["levels"])),
        paths=("Edit Mesh/Add Divisions",), missing=("Minimum length", "Worldspace")),
    Window("average_vertices", "Average Vertices Options", "Average", None, [
        F("amount", "Smoothing amount:", "int", 10, lo=0, hi=100)],
        lambda c, v: _edit(c, "allset.average_vertices", 'VERT', iterations=max(0, v["amount"])),
        paths=("Edit Mesh/Average Vertices",)),
    Window("edit_edge_flow", "Edit Edge Flow Options", "Edit", None, [
        F("flow", "Adjust Edge Flow", "float", 1.0, lo=-1.0, hi=2.0)],
        lambda c, v: _edit(c, "allset.edge_flow", 'EDGE', flow=v["flow"]), paths=("Edit Mesh/Edit Edge Flow",)),
    Window("wedge", "Wedge Face Options", "Wedge Face", None, [
        F("angle", "Arc angle:", "float", 90.0, lo=-360.0, hi=360.0),
        F("divisions", "Divisions:", "int", 4, lo=1, hi=256)],
        lambda c, v: bpy.ops.allset.wedge('EXEC_DEFAULT', angle=v["angle"], divisions=v["divisions"]),
        paths=("Edit Mesh/Wedge",)),
    Window("chamfer_vertices", "Chamfer Vertex Options", "Chamfer Vertex", None, [
        F("width", "Width:", "float", 0.25, lo=0.0, hi=1.0),
        F("remove_face", "", "bool", False, text="Remove the face after chamfer")], _run_chamfer,
        paths=("Edit Mesh/Chamfer Vertices",)),
    Window("duplicate_faces", "Duplicate Face Options", "Duplicate", None, [
        F("separate", "", "bool", True, text="Separate duplicated faces"),
        F("offset", "Offset:", "float", 0.0, lo=-10.0, hi=10.0)], _chip_off(True), paths=("Edit Mesh/Duplicate",)),
    Window("extract_faces", "Extract Options", "Extract", None, [
        F("separate", "", "bool", True, text="Separate extracted faces"),
        F("offset", "Offset:", "float", 0.0, lo=-10.0, hi=10.0)], _chip_off(False), paths=("Edit Mesh/Extract",)),
    Window("reverse_normals", "Reverse Normals Options", "Reverse Normals", None, [
        F("on", "Reverse normals on:", "enum", "Selected faces",
          items=("Selected faces", "Selected faces, then extract", "All faces in the shell"))], _run_reverse,
        paths=("Mesh Display/Reverse",),
        missing=("User Normals: Preserve user normals direction (Blender turns the custom normals with the faces)",)),

    # Create > Lights / Cameras
    Window("point_light", "Create Point Light Options", "Create", None, _light_fields(), _light('POINT_LIGHT'),
           paths=("Create/Lights/Point Light",), missing=_light_missing(placement=False)),
    Window("directional_light", "Create Directional Light Options", "Create", None, _light_fields(decay=False),
           _light('DIRECTIONAL_LIGHT'), paths=("Create/Lights/Directional Light",),
           missing=_light_missing(decay=False)),
    Window("spot_light", "Create Spot Light Options", "Create", None, _light_fields(spot=True),
           _light('SPOT_LIGHT', spot=True), paths=("Create/Lights/Spot Light",), missing=_light_missing(spot=True)),
    Window("area_light", "Create Area Light Options", "Create", None, _light_fields(), _light('AREA_LIGHT'),
           paths=("Create/Lights/Area Light",), missing=_light_missing()),
    _camera_window("camera", "Create Camera Options", 'CAMERA', "Create/Cameras/Camera"),
    _camera_window("camera_aim", "Create Camera and Aim Options", 'CAMERA_AIM', "Create/Cameras/Camera and Aim"),
    _camera_window("camera_aim_up", "Create Camera, Aim, and Up Options", 'CAMERA_AIM_UP',
                   "Create/Cameras/Camera, Aim and Up"),

    # Curves / Modify
    Window("insert_knot", "Insert Knot Options", "Insert", None, [
        F("location", "Insert location:", "enum", "At selection", items=("At selection", "Between selections")),
        F("mode", "Multiplicity:", "enum", "Increase by", items=("Set to", "Increase by")),
        F("number", "Multiplicity:", "int", 1, lo=1, hi=7),
        F("keep_original", "", "bool", False, text="Keep original")], _run_insert_knot, paths=("Curves/Insert Knot",)),
    Window("extend_curve", "Extend Curve Options", "Extend", None, [
        F("type", "Extension type:", "enum", "Linear", items=("Linear", "Circular", "Extrapolate")),
        F("distance", "Distance:", "float", 1.0, lo=0.0, hi=100.0),
        F("at", "Extend curve at:", "enum", "End", items=("Start", "End", "Both")),
        F("keep_original", "", "bool", False, text="Keep original")], _run_extend_curve,
        paths=("Curves/Extend/Extend Curve",),
        missing=("Extend method: Point (Distance only)", "Join to original: off (always joined)",
                 "Remove multiple knots: off")),
    Window("offset_curve", "Offset Curve Options", "Offset", None, [
        F("distance", "Offset distance:", "float", 1.0, lo=-100.0, hi=100.0)], _run_offset_curve,
        paths=("Curves/Offset/Offset Curve",),
        missing=("Normal direction: Active view (Geometry average only)", "Connect breaks: Circular / Off",
                 "Loop cutting / Cutting radius", "Max subdivision density", "Use tolerance / Tolerance",
                 "Curve range: Partial")),
    Window("align_objects", "Align Objects Options", "Align", None, [
        F("mode", "Align mode:", "enum", "Mid", items=("Min", "Mid", "Max", "Dist", "Stack")),
        F("x", "Align in:", "bool", True, text="World X"), F("y", "", "bool", False, text="World Y"),
        F("z", "", "bool", False, text="World Z"),
        F("align_to", "Align to:", "enum", "Selection average", items=("Selection average", "Last selected object"))],
        _run_align_objects, paths=("Modify/Snap Align Objects/Align Objects",)),
]
