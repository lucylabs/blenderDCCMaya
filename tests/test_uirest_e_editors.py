"""uirest lane E: editor menu option windows and items (Graph Editor, Dope Sheet, UV Editor, Shape Editor, Trax,
Reference / Script Editor), matched to GUI Maya 2027.3's editor recordings (parity/ui/out/editors).

Each window has Maya's title / command button / fields; running it with non-default values changes the result the
way the field says (operators/option_windows_uirest_e.py, ui/menu_map_uirest_e.py, operators/uirest_e_ops.py)."""

from importlib import import_module

import bmesh
import bpy

import kit

ow = import_module(kit.MODULE + ".operators.option_windows")
owe = import_module(kit.MODULE + ".operators.option_windows_uirest_e")
mob = import_module(kit.MODULE + ".ui.menu_option_box")
menu_map = import_module(kit.MODULE + ".ui.menu_map")
bs = import_module(kit.MODULE + ".operators.blend_shapes_227")

GE, DS = "Graph Editor", "Dope Sheet"


def _reset():
    if bpy.context.active_object is not None and bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _keyed(times=(1, 5, 10, 15, 20), values=None):
    _reset()
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    for i, t in enumerate(times):
        ob.location.x = values[i] if values else float(i)
        ob.keyframe_insert("location", index=0, frame=t)
    for fc in kit.fcurves(ob):
        for kp in fc.keyframe_points:
            kp.select_control_point = kp.select_left_handle = kp.select_right_handle = False
    return ob


def _tx(ob):
    return next(fc for fc in kit.fcurves(ob) if fc.data_path == "location" and fc.array_index == 0)


def _times(ob):
    return [round(kp.co.x, 3) for kp in _tx(ob).keyframe_points]


class Editor:
    """A Graph Editor (or Dope Sheet) in the first area for the duration of a with block."""

    def __init__(self, ui_type='FCURVES'):
        self.ui_type = ui_type

    def __enter__(self):
        self.area = bpy.context.window_manager.windows[0].screen.areas[0]
        self.old = self.area.ui_type
        self.area.ui_type = self.ui_type
        region = next(r for r in self.area.regions if r.type == 'WINDOW')
        self.ctx = bpy.context.temp_override(area=self.area, region=region, space_data=self.area.spaces.active)
        self.ctx.__enter__()
        return self

    def __exit__(self, *exc):
        self.ctx.__exit__(*exc)
        self.area.ui_type = self.old


def _run(path, **values):
    w = ow.find_path(path)
    assert w is not None, path
    return ow.run(w, bpy.context, values)


# --- windows exist with Maya's titles / fields --------------------------------------------------------------------

def test_windows_found_by_path():
    want = {
        f"{GE}/Edit/Cut": ("Cut Keys Options", "Cut Keys"), f"{DS}/Edit/Snap": ("Snap Keys Options", "Snap Keys"),
        f"{GE}/Keys/Remove Key/Ripple Delete": ("Ripple Delete Options", "Apply and Close"),
        f"{DS}/Keys/Remove Key/Unsnapped": ("Remove Unsnapped Keys Options", "Remove Unsnapped"),
        f"{GE}/Curves/Smooth Filter (Butterworth)": ("Smooth Filter (Butterworth) Options", "Apply and Close"),
        f"{GE}/Curves/Clamp Curves": ("Clamp Curve Options", "Clamp"),
        f"{DS}/Channels/Offset Keys": ("Offset Curve Options", "Offset"),
        f"{GE}/Tangents/Out Tangent/Auto/Auto Custom": ("Auto Custom Tangent Options", "Out Auto Custom"),
        "UV Editor/Modify/Match Grid": ("Match Grid Options", "Apply and Close"),
        "UV Editor/View/Shaded": ("UV Map Shading Options", "Apply and Close"),
        "UV Editor/Create/Cylindrical": ("Cylindrical Mapping Options", "Project"),
        "Shape Editor/Shapes/Mirror Target": ("Mirror Target Options", "Apply and Close"),
        "Trax Editor/Edit/Split": ("Split Clip Options", "Split Clip"),
        "Reference Editor/File/Create Reference...": ("Reference Options", "Reference"),
    }
    for path, (title, command) in want.items():
        w = ow.find_path(path)
        assert w is not None and (w.title, w.action) == (title, command), (path, w and w.title)
        assert mob.option_kind(path) == "window", path
        assert hasattr(bpy.types, "ALLSET_OT_opt_" + w.key), path
    # the editors' key windows have no Objects / Hierarchy / Channels rows (the main menu's keep them)
    cut = ow.find_path(f"{GE}/Edit/Cut")
    assert [f.label for f in cut.fields] == ["Time range:", "Start time:", "End time:", "Method:", "Adjustment:",
                                             "Connect:"]
    assert ow.find_path("Key/Cut Keys").fields[0].label == "Hierarchy:"
    # the UV Editor's projection boxes open the main UV menu's windows (same saved values)
    assert ow.find_path("UV Editor/Create/Spherical") is ow.find_path("UV/Spherical")
    sh = ow.find_path("UV Editor/View/Shaded").defaults()
    assert sh == {"front_alpha": 0.25, "back_alpha": 0.25}
    rb = ow.find_path(f"{GE}/Keys/Remove Key/Before Current Frame")
    assert [f.label for f in rb.fields] == ["Set key(s) at boundary:"] and rb.defaults() == {"boundary": True}


# --- Graph Editor / Dope Sheet -----------------------------------------------------------------------------------

def test_editor_delete_time_range():
    ob = _keyed()
    with Editor():
        _run(f"{GE}/Edit/Delete", time_range="Start/End", start=4.0, end=11.0)
    assert _times(ob) == [1, 15, 20], "only the keys inside Start / End go"


def test_remove_before_boundary_key():
    ob = _keyed()
    bpy.context.scene.frame_set(12)
    with Editor():
        _run(f"{GE}/Keys/Remove Key/Before Current Frame", boundary=False)
    assert _times(ob) == [15, 20]
    ob = _keyed()
    bpy.context.scene.frame_set(12)
    with Editor():
        _run(f"{GE}/Keys/Remove Key/Before Current Frame")
    assert _times(ob) == [12, 15, 20], "a key at the current frame keeps the curve's value there"


def test_remove_unsnapped_custom_range():
    ob = _keyed(times=(1, 2.5, 10, 12.5))
    with Editor():
        _run(f"{GE}/Keys/Remove Key/Unsnapped", time_range="Custom", start=5.0, end=20.0)
    assert _times(ob) == [1, 2.5, 10], "the unsnapped key outside the range stays"


def test_clamp_and_offset_windows():
    ob = _keyed(values=(0.0, 4.0, 1.0, 6.0, 2.0))
    with Editor():
        _run(f"{GE}/Curves/Clamp Curves", limit=3.0, side="Upper Limit")
        assert max(kp.co.y for kp in _tx(ob).keyframe_points) == 3.0
        _run(f"{GE}/Curves/Clamp Curves", limit=1.5, side="Lower Limit")
        assert min(kp.co.y for kp in _tx(ob).keyframe_points) == 1.5
        _run(f"{GE}/Curves/Offset Curves", frames=50.0, how="Offset to")
    assert _times(ob)[0] == 50


def test_resample_time_step():
    ob = _keyed(times=(1, 9), values=(0.0, 8.0))
    with Editor():
        _run(f"{GE}/Curves/Resample Curve", step=2.0)
    assert _times(ob) == [1, 3, 5, 7, 9]


def test_bookmark_option_box_names_it():
    ob = _keyed()
    ob.select_set(True)
    with Editor():
        assert bpy.ops.allset.uirest_e_bookmark('EXEC_DEFAULT', action='OBJECTS', name="walkCycle") == {'FINISHED'}
    coll = bpy.data.collections.get("walkCycle")
    assert coll is not None and ob.name in coll.objects
    assert menu_map.MAP[f"{GE}/List/Bookmarks/Bookmark Current Objects"] == ("allset.uirest_e_bookmark",
                                                                            {"action": 'OBJECTS'})
    bpy.data.collections.remove(coll)


# --- UV Editor ----------------------------------------------------------------------------------------------------

def _plane_edit():
    _reset()
    bpy.ops.mesh.primitive_plane_add(size=2)
    ob = bpy.context.active_object
    for d in ob.data.uv_layers.active.data:
        d.uv = (d.uv[0] * 0.5 + 0.013, d.uv[1] * 0.5 + 0.013)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.context.scene.tool_settings.use_uv_select_sync = True
    bpy.ops.mesh.select_all(action='SELECT')
    return ob


def _uvs(ob):
    bm = bmesh.from_edit_mesh(ob.data)
    uv = bm.loops.layers.uv.active
    return sorted({(round(l[uv].uv.x, 4), round(l[uv].uv.y, 4)) for f in bm.faces for l in f.loops})


def test_match_grid_size_and_pixel_border():
    ob = _plane_edit()
    _run("UV Editor/Modify/Match Grid", grid_u=10, grid_v=10, move_to="Pixel center")
    assert _uvs(ob)[0] == (0.05, 0.05), "0.013 -> the centre of its 1/10 cell"
    bpy.ops.object.mode_set(mode='OBJECT')
    ob = _plane_edit()
    _run("UV Editor/Modify/Match Grid", grid_u=10, grid_v=10, move_to="Pixel border")
    assert _uvs(ob)[0] == (0.0, 0.0), "0.013 -> the nearest 1/10 grid line"
    bpy.ops.object.mode_set(mode='OBJECT')


def test_new_uv_set_windows():
    _reset()
    bpy.ops.mesh.primitive_plane_add(size=2)
    ob = bpy.context.active_object
    _run("UV Editor/UV Sets/Copy UVs to UV Set/Copy into New UV Set", set_name="copied")
    _run("UV Editor/UV Sets/Create Empty UV Set", set_name="blank")
    names = [l.name for l in ob.data.uv_layers]
    assert names[-2:] == ["copied", "blank"]
    assert ob.data.uv_layers["copied"].uv[0].vector[:] == ob.data.uv_layers[0].uv[0].vector[:]
    assert all(d.vector[:] == (0.0, 0.0) for d in ob.data.uv_layers["blank"].uv)


def test_uv_statistics_parts():
    owe._restyle("e_uv_statistics", {"shells": True, "overlapping": False, "reversed": True})
    try:
        text = "(1/2) UV shells, (0/0) overlapping UVs, (0/1) reversed UVs"
        assert owe.hud_statistics(text) == "(1/2) UV shells, (0/1) reversed UVs"
    finally:
        owe._STYLE.clear()
    assert owe.face_alphas() == (0.25, 0.25) and owe.border_px() == 2.0


# --- Shape Editor -------------------------------------------------------------------------------------------------

def test_shape_editor_inbetween_custom_weight():
    _reset()
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.active_object
    ob.select_set(True)
    assert bpy.ops.allset.shape_create() == {'FINISHED'}
    assert bpy.ops.allset.shape_add_target() == {'FINISHED'}
    key = ob.data.shape_keys
    target = key.key_blocks[-1].name
    bpy.context.window_manager.allset_se_current = f"{key.name}/{len(key.key_blocks) - 1}"
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    key.key_blocks[target].value = 0.0
    res = _run("Shape Editor/Create/Add In-Between Target")
    assert isinstance(res, str) and "between 0 and 1" in res, "weight 0: Maya's current weight can't be used"
    assert _run("Shape Editor/Create/Add In-Between Target", influence="Custom", weight=0.3) == {'FINISHED'}
    assert [round(w, 3) for w, _n in bs.inbetweens(key)[target]] == [0.3]
    key.key_blocks[target].value = 0.6
    assert _run("Shape Editor/Create/Add In-Between Target") == {'FINISHED'}
    assert [round(w, 3) for w, _n in bs.inbetweens(key)[target]] == [0.3, 0.6], "the target's current weight"


def test_shape_flip_mirror_axis_values():
    w = ow.find_path("Shape Editor/Shapes/Mirror Target")
    assert w.defaults() == {"direction": "-", "axis": "Object X"}
    assert ow.find_path("Shape Editor/Shapes/Flip Target").fields[0].items == ("Object X", "Object Y", "Object Z")


# --- Script Editor ------------------------------------------------------------------------------------------------

def test_script_editor_rename_tab():
    text = bpy.data.texts.new("script1")
    area = bpy.context.window_manager.windows[0].screen.areas[0]
    old = area.ui_type
    area.ui_type = 'TEXT_EDITOR'
    area.spaces.active.text = text
    try:
        with bpy.context.temp_override(area=area, space_data=area.spaces.active):
            assert bpy.ops.allset.uirest_e_rename_tab('EXEC_DEFAULT', name="rigTools") == {'FINISHED'}
    finally:
        area.ui_type = old
    assert text.name == "rigTools"
    bpy.data.texts.remove(text)
    assert menu_map.MAP["Script Editor/Tabs/Rename Tab..."] == "allset.uirest_e_rename_tab"
