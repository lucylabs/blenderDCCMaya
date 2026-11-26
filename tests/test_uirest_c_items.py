"""uirest lane C: Maya window / editor / tool items the menus left greyed, mapped to kit operators
(ui/menu_map_uirest_c.py, operators/uirest_c_ops.py): IK Handle Size, Channel Control, Namespace Editor, Use
Constraints, Paint Reduce / Transfer / Soft Body weights, nCloth Paint Texture Properties, GPU Cache Refresh All, and
the Character Set Editor item of Set Current Character Set."""
from importlib import import_module

import bpy

import kit

menu_map = import_module(kit.MODULE + ".ui.menu_map")
mmc = import_module(kit.MODULE + ".ui.menu_map_uirest_c")
ops = import_module(kit.MODULE + ".operators.uirest_c_ops")
cb_keys = import_module(kit.MODULE + ".ui.cb_keys")
units = import_module(kit.MODULE + ".operators.units")
menu_tree = import_module(kit.MODULE + ".ui.menu_tree")


def _clear():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for key in ("allset_ik_handle_size", "allset_namespaces", "allset_namespace"):
        if key in bpy.context.scene:
            del bpy.context.scene[key]


def _cube(name, x=0.0):
    bpy.ops.mesh.primitive_cube_add(location=(x, 0.0, 0.0))
    ob = bpy.context.active_object
    ob.name = name
    return ob


def _only(ob):
    for o in bpy.context.selected_objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def test_paths_are_menu_paths_and_operators_exist():
    paths = {p for p, _it in menu_tree.iter_items()}
    assert len(mmc.MAP) == 13
    for path, action in mmc.MAP.items():
        assert path in paths, path
        assert menu_map.MAP[path] == action, path
        op = action if isinstance(action, str) else action[0]
        mod, name = op.split(".")
        assert hasattr(getattr(bpy.ops, mod), name), op
        assert getattr(getattr(bpy.ops, mod), name).get_rna_type() is not None


def test_ik_handle_size_scales_handles_and_new_handles():
    _clear()
    scene = bpy.context.scene
    h = bpy.data.objects.new("ikHandle1", None)
    scene.collection.objects.link(h)
    h["allset_node_type"] = "ikHandle"
    other = bpy.data.objects.new("null1", None)
    scene.collection.objects.link(other)
    other.empty_display_size = 0.5
    assert bpy.ops.allset.uirest_c_ik_handle_size(size=2.5) == {'FINISHED'}
    unit = units.maya_unit(scene)
    assert abs(h.empty_display_size - 2.5 * unit) < 1e-6
    assert abs(other.empty_display_size - 0.5) < 1e-6       # only IK handles
    assert abs(ops.ik_handle_size(scene) - 2.5) < 1e-6
    bpy.ops.allset.uirest_c_ik_handle_size(size=1.0)
    assert abs(h.empty_display_size - unit) < 1e-6
    _clear()
    assert ops.ik_handle_size(scene) == 1.0                 # Maya's default


def test_channel_control_states_and_lock():
    _clear()
    ob = _cube("pCube1")
    _only(ob)
    assert ops.channel_state(ob, "tx") == 'KEYABLE'
    assert bpy.ops.allset.uirest_c_channel_state(key="tx", state='HIDDEN') == {'FINISHED'}
    assert cb_keys.is_hidden(ob, "tx") and not cb_keys.is_keyable(ob, "tx")
    bpy.ops.allset.uirest_c_channel_state(key="ry", state='DISPLAYED')
    assert not cb_keys.is_hidden(ob, "ry") and not cb_keys.is_keyable(ob, "ry")
    assert ops.channel_state(ob, "ry") == 'DISPLAYED'
    bpy.ops.allset.uirest_c_channel_state(key="tx", state='KEYABLE')
    assert ops.channel_state(ob, "tx") == 'KEYABLE'
    assert ops.channel_state(ob, "ry") == 'DISPLAYED'       # other channels kept
    assert bpy.ops.allset.uirest_c_channel_lock(key="sz") == {'FINISHED'}
    assert ob.lock_scale[cb_keys.channel_path("sz", ob)[1]]
    bpy.ops.allset.uirest_c_channel_lock(key="sz")
    assert not any(ob.lock_scale)
    # an extra attribute is a channel too
    ob["speed"] = 1.0
    assert bpy.ops.allset.uirest_c_channel_state(key="cp:speed", state='DISPLAYED') == {'FINISHED'}
    assert not cb_keys.is_keyable(ob, "cp:speed")
    assert bpy.ops.allset.uirest_c_channel_state(key="nope", state='HIDDEN') == {'CANCELLED'}
    assert bpy.ops.allset.uirest_c_channel_control() == {'FINISHED'}


def test_namespace_editor_actions():
    _clear()
    a = _cube("pCube1")
    b = _cube("pCube2", 3.0)
    run = bpy.ops.allset.uirest_c_namespace_action
    assert run(action='NEW', name="chr") == {'FINISHED'}
    _only(a)
    assert run(action='ADD') == {'FINISHED'}
    assert a.name == "chr:pCube1" and b.name == "pCube2"
    assert run(action='CURRENT') == {'FINISHED'}
    assert bpy.context.scene["allset_namespace"] == "chr"
    _only(b)
    assert run(action='SELECT') == {'FINISHED'}
    assert a.select_get() and not b.select_get()
    assert run(action='RENAME', name="hero") == {'FINISHED'}
    assert a.name == "hero:pCube1"
    # not empty: removed only with its contents moved (here to the root)
    try:
        run(action='DELETE', contents='EMPTY')
        raise AssertionError("a namespace with nodes in it was removed")
    except RuntimeError as ex:
        assert "not empty" in str(ex)
    assert run(action='DELETE', contents='ROOT') == {'FINISHED'}
    assert a.name == "pCube1" and "hero" not in list(bpy.context.scene.get("allset_namespaces", []))
    assert run(action='PICK', namespace="") == {'FINISHED'}
    assert run(action='DELETE') == {'CANCELLED'}               # the root stays
    assert bpy.ops.allset.uirest_c_namespace_editor() == {'FINISHED'}
    _clear()


def test_paint_tools_option_box_is_the_tool():
    mob = import_module(kit.MODULE + ".ui.menu_option_box")
    for path in ("Mesh Tools/Paint Reduce Weights", "Mesh Tools/Paint Transfer Attributes",
                 "nParticles/Paint Soft Body Weights Tool"):
        op = getattr(bpy.ops.allset, mmc.MAP[path].split(".")[1])
        assert "option_box" in op.get_rna_type().properties, path
        assert mob.option_kind(path) == "dialog", path
    assert bpy.ops.allset.uirest_c_paint_transfer_weights.get_rna_type().name == "Paint Attributes Tool"


def test_paint_reduce_and_transfer_weights():
    _clear()
    ob = _cube("pCube1")
    assert bpy.ops.allset.uirest_c_paint_reduce_weights() == {'CANCELLED'}     # no Reduce yet
    md = ob.modifiers.new("polyReduce1", 'DECIMATE')
    md.decimate_type = 'UNSUBDIV'
    assert bpy.ops.allset.uirest_c_paint_reduce_weights() == {'FINISHED'}
    assert ob.mode == 'WEIGHT_PAINT' and md.decimate_type == 'COLLAPSE'
    assert md.vertex_group == "polyReduce1Weights" == ob.vertex_groups.active.name
    vg = ob.vertex_groups[md.vertex_group]
    assert all(abs(vg.weight(v.index) - 1.0) < 1e-6 for v in ob.data.vertices)
    bpy.ops.object.mode_set(mode='OBJECT')
    dt = ob.modifiers.new("transferAttributes1", 'DATA_TRANSFER')
    assert bpy.ops.allset.uirest_c_paint_transfer_weights() == {'FINISHED'}
    assert dt.vertex_group == "transferAttributes1Weights" == ob.vertex_groups.active.name
    bpy.ops.object.mode_set(mode='OBJECT')
    # a group the modifier already reads is the one painted
    dt.vertex_group = "polyReduce1Weights"
    bpy.ops.allset.uirest_c_paint_transfer_weights()
    assert ob.vertex_groups.active.name == "polyReduce1Weights"
    _clear()


def test_paint_soft_body_goal_weights():
    _clear()
    ob = _cube("pCube1")
    md = ob.modifiers.new("Softbody", 'SOFT_BODY')
    s = md.settings
    s.use_goal = False
    s.goal_min, s.goal_max, s.goal_default = 0.0, 1.0, 0.7
    assert bpy.ops.allset.uirest_c_paint_soft_body_weights() == {'FINISHED'}
    assert s.use_goal and s.vertex_group_goal == "SoftbodyGoal"
    vg = ob.vertex_groups["SoftbodyGoal"]
    # the goal stays where it was until painted: Goal Default as a weight between Goal Min and Max
    assert abs(vg.weight(0) - 0.7) < 1e-5
    bpy.ops.object.mode_set(mode='OBJECT')
    _clear()


def test_ncloth_paint_texture_paints_the_cloth_group():
    _clear()
    ob = _cube("pCube1")
    ob.modifiers.new("Cloth", 'CLOTH')
    _only(ob)
    assert bpy.ops.allset.uirest_c_ncloth_paint_texture(attr='BEND') == {'FINISHED'}
    cloth = next(m for m in ob.modifiers if m.type == 'CLOTH')
    assert cloth.settings.vertex_group_bending == "nClothBend" == ob.vertex_groups.active.name
    assert ob.mode == 'WEIGHT_PAINT'
    bpy.ops.object.mode_set(mode='OBJECT')
    _clear()


def test_gpu_cache_refresh_reloads_alembic():
    import os
    import tempfile
    _clear()
    _cube("pCube1")
    path = os.path.join(tempfile.mkdtemp(), "c.abc")
    bpy.ops.wm.alembic_export(filepath=path, selected=False)
    _clear()
    bpy.ops.wm.alembic_import(filepath=path)
    assert len(bpy.data.cache_files) >= 1
    assert bpy.ops.allset.uirest_c_gpu_cache_refresh() == {'FINISHED'}
    _clear()
    os.remove(path)


def test_character_set_editor_item_in_set_current_menu():
    calls = []

    class Lay:
        def operator(self, idname, text="", icon='NONE', **_k):
            calls.append((idname, text))
            return type("P", (), {})()

        def separator(self):
            pass

    cls = bpy.types.ALLSET_MT_character_set_current
    cls.draw(type("M", (), {"layout": Lay()})(), bpy.context)
    assert ("allset.menu_run", "Character Set Editor") in calls
    assert any(t == "None" for _i, t in calls)


class _Lay:
    """A stand-in layout recording what a panel draws."""

    def __init__(self, out):
        self.out = out
        self.enabled = True

    def _sub(self, *_a, **_k):
        return _Lay(self.out)
    row = column = box = grid_flow = _sub

    def label(self, text="", **_k):
        self.out.append(("label", text))

    def operator(self, idname, text="", **_k):
        self.out.append(("op", idname, text))
        return type("P", (), {})()

    def prop(self, data, name, text="", **_k):
        assert hasattr(data, name), name
        self.out.append(("prop", name))

    def separator(self, **_k):
        pass


def test_editor_panels_draw():
    _clear()
    ob = _cube("pCube1")
    _only(ob)
    bpy.ops.allset.uirest_c_namespace_action(action='NEW', name="chr")
    for cls, want in ((ops.ALLSET_PT_uirest_c_channel_control, ("op", "allset.uirest_c_channel_state", "Keyable")),
                      (ops.ALLSET_PT_uirest_c_namespace_editor, ("op", "allset.uirest_c_namespace_action", "New")),
                      (ops.ALLSET_PT_uirest_c_selection_constraints, ("op", "mesh.select_face_by_sides", "Quads"))):
        out = []
        cls.draw(type("P", (), {"layout": _Lay(out), "bl_label": cls.bl_label})(), bpy.context)
        assert ("label", cls.bl_label) in out and want in out, (cls.__name__, out)
    _clear()
