"""uirest lane d: Maya Tool Settings of the sculpting / click tools (ui/tool_settings_uirest.py) and the tool context
commands (command_line/cmds_uirest_ops.py).

GUI Maya 2027.3 (parity/ui/out/tools/maya_tools.jsonl, parity 4200-4216): the Sculpt Tool starts with Size 25 (World)
and Strength 15 (Smooth 100), the click tools' Tool Settings rows (Joint Tool: Create IK handle, Orient Joint to
World, Secondary Axis World Orientation Y +, ...), and each context command reads / edits the tool's settings."""

import math
from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
tsu = import_module(kit.MODULE + ".ui.tool_settings_uirest")
ts_mod = import_module(kit.MODULE + ".ui.tool_settings")


class Rec:
    """A stand-in layout that records label / property / operator texts."""

    def __init__(self, log):
        self.log, self.enabled, self.active, self.alignment = log, True, True, 'EXPAND'

    def _child(self, *a, **k):
        return Rec(self.log)
    row = column = split = box = grid_flow = _child

    def panel(self, *a, **k):
        return Rec(self.log), Rec(self.log)

    def label(self, text="", **k):
        self.log.append(("label", text))

    def prop(self, data, name, text=None, **k):
        self.log.append(("prop", text if text is not None else name, getattr(data, name)))

    def operator(self, idname, text=None, **k):
        self.log.append(("op", text))
        return type("P", (), {})()

    def separator(self, *a, **k):
        pass


def _view():
    area = next(a for a in bpy.context.screen.areas if a.type == 'VIEW_3D')
    return area, next(r for r in area.regions if r.type == 'WINDOW')


def _sphere():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    bpy.ops.mesh.primitive_uv_sphere_add()
    return bpy.context.active_object


def _sculpt(brush):
    _sphere()
    area, region = _view()
    with bpy.context.temp_override(area=area, region=region):
        res = bpy.ops.allset.sculpt_tool(brush=brush)
    return res


def test_sculpt_tool_starts_with_mayas_size_and_strength():
    bpy.context.scene.pop(tsu.DEFAULTS_PROP, None)
    if _sculpt("Draw") != {'FINISHED'} or tsu._brush() is None:
        return                                    # no essentials brushes in this build
    b = tsu._brush()
    b.pop(tsu.DEFAULTS_PROP, None)
    assert tsu.sculpt_defaults(bpy.context, "Draw")
    assert tsu.sculpt_title(bpy.context) == "Sculpt Tool"
    assert abs(tsu.get_size() - 25.0) < 1e-3 and not tsu.get_screen_space()     # Size 25, World
    assert abs(tsu.get_strength() - 15.0) < 1e-3
    assert not tsu.get_inverted()
    log = []
    assert tsu.draw_dock(Rec(log), bpy.context)
    labels = [x[1] for x in log if x[0] == "label"]
    assert labels[0] == "Sculpt Tool"
    order = [lab for lab in labels if lab in ("Size:", "Size Units:", "Strength:", "Direction:", "Symmetry:")]
    assert order[:5] == ["Size:", "Size Units:", "Strength:", "Direction:", "Symmetry:"]
    assert ("prop", "Invert", False) in log and ("op", "Buildup:") not in log
    assert any(x[0] == "op" and x[1] == "50.000" for x in log)      # Buildup greyed with Maya's value


def test_sculpt_settings_drive_the_brush():
    if _sculpt("Draw") != {'FINISHED'} or tsu._brush() is None:
        return
    b = tsu._brush()
    pg = bpy.context.window_manager.allset_uirest_ts
    pg.sc_strength = 40.0
    assert abs(b.strength - 0.4) < 1e-6 or bpy.context.tool_settings.sculpt.unified_paint_settings.use_unified_strength
    own = b.direction
    pg.sc_invert = True
    assert b.direction != own and pg.sc_invert
    pg.sc_invert = False
    assert b.direction == own
    pg.sc_symmetry = "Object Y"                      # Maya Y = Blender Z
    sc = bpy.context.tool_settings.sculpt
    assert (sc.use_symmetry_x, sc.use_symmetry_y, sc.use_symmetry_z) == (False, False, True)
    pg.sc_size = 3.0
    assert abs(tsu.get_size() - 3.0) < 1e-4
    pg.sc_units = "Screen Pixels"
    assert tsu.get_screen_space() and abs(tsu.get_size() - 3.0) < 0.51
    pg.sc_direction = "Camera"
    assert b.sculpt_plane == 'VIEW'
    tsu.reset(bpy.context, "Sculpt Tool")
    assert abs(tsu.get_size() - 25.0) < 1e-3 and abs(tsu.get_strength() - 15.0) < 1e-3 and tsu.get_mirror() == 0


def test_click_tool_rows_and_store():
    _sphere()
    tsu.reset(bpy.context, "Joint Tool")
    tsu.make_current("allset.joint_tool", bpy.context)
    try:
        assert tsu.current_title(bpy.context) == "Joint Tool"
        log = []
        assert tsu.draw_dock(Rec(log), bpy.context)
        props = {x[1]: x[2] for x in log if x[0] == "prop"}
        assert props["Create IK handle"] is False and props["Orient Joint to World:"] is False
        assert props["Auto orient secondary axis"] is True
        pg = bpy.context.window_manager.allset_uirest_ts
        assert (pg.jt_world, pg.jt_sign) == ("Y", "+")       # Maya's yup
        pg.jt_world = "Z"                                     # Maya Z+ = Blender -Y
        st = tsu.store("allset.joint_tool")
        assert (st.secondary_world, st.secondary_sign) == ("Y", "-")
    finally:
        tsu.forget()
    assert tsu.current_title(bpy.context) is None
    tsu.reset(bpy.context, "Joint Tool")
    assert tsu.store("allset.joint_tool").secondary_world == "Z"


def test_context_commands_read_and_set_the_tools():
    ts = bpy.context.scene.tool_settings
    assert cmds.contextInfo("Move", exists=True) and cmds.contextInfo("Rotate", c=True) == "manipRotate"
    cmds.manipRotateContext("Rotate", e=True, snapValue=45.0)
    assert abs(math.degrees(ts.snap_angle_increment_3d) - 45.0) < 1e-4
    assert cmds.manipRotateContext("Rotate", q=True, snapValue=True) == 45.0
    cmds.manipMoveContext("Move", e=True, preserveChildPosition=True, tweakMode=True)
    assert ts.use_transform_skip_children and not cmds.manipMoveContext("Move", q=True, tweakMode=True)
    cmds.manipMoveContext("Move", e=True, preserveChildPosition=False)
    # a made context starts with the command's factory values and drives the kit tool
    if not cmds.contextInfo("polySelectEditContext", exists=True):
        cmds.polySelectEditCtx("polySelectEditContext")
    cmds.polySelectEditCtx("polySelectEditContext", e=True, divisions=4, splitType=2)
    loops = bpy.context.scene.allset_loop_tools
    assert (loops.iel_loops, loops.iel_position) == (4, 'MULTIPLE')
    assert cmds.polySelectEditCtx("polySelectEditContext", q=True, divisions=True) == 4
    cmds.polySelectEditCtx("polySelectEditContext", e=True, divisions=2, splitType=1)
    if not cmds.contextInfo("polyMergeVertexContext", exists=True):
        cmds.targetWeldCtx("polyMergeVertexContext")
    cmds.targetWeldCtx("polyMergeVertexContext", e=True, mergeToCenter=1)
    assert bpy.context.scene.allset_mesh_tools.weld_merge_to == 'CENTER'
    cmds.targetWeldCtx("polyMergeVertexContext", e=True, mergeToCenter=0)
    if not cmds.contextInfo("pencilContext", exists=True):
        cmds.curveSketchCtx("pencilContext")
    cmds.curveSketchCtx("pencilContext", e=True, degree=1)
    assert ts.curve_paint_settings.curve_type == 'POLY'
    cmds.curveSketchCtx("pencilContext", e=True, degree=3)
    assert ts.curve_paint_settings.curve_type == 'BEZIER'


def test_click_tool_contexts_are_the_stored_options():
    if not cmds.contextInfo("ikSplineHandleContext", exists=True):
        cmds.ikSplineHandleCtx("ikSplineHandleContext")
    cmds.ikSplineHandleCtx("ikSplineHandleContext", e=True, numSpans=3, twistType="easeIn")
    st = tsu.store("allset.ik_spline_handle")
    assert (st.spans, st.twist_type) == (3, 1)
    assert bpy.context.window_manager.allset_uirest_ts.spl_twist == "Ease in"
    if not cmds.contextInfo("jointContext", exists=True):
        cmds.jointCtx("jointContext")
    cmds.jointCtx("jointContext", e=True, secondaryAxisOrient="zup", createIKHandle=True, autoJointOrient="xzy")
    j = tsu.store("allset.joint_tool")
    assert (j.secondary_world, j.secondary_sign, j.create_ik, j.secondary_axis) == ("Y", "-", True, "Z")
    cmds.jointCtx("jointContext", e=True, autoJointOrient="yzx")          # primary Y: not in the kit, unchanged
    assert cmds.jointCtx("jointContext", q=True, autoJointOrient=True) == "xzy"
    tsu.reset(bpy.context, "Joint Tool")
    tsu.reset(bpy.context, "IK Spline Handle Tool")
    assert cmds.jointCtx("jointContext", q=True, secondaryAxisOrient=True) == "yup"


def test_tool_settings_hook():
    _sphere()
    tsu.make_current("allset.ik_handle", bpy.context)
    try:
        assert ts_mod.has_maya_sections(bpy.context)
        log = []
        ts_mod.draw_dock(Rec(log), bpy.context)
        assert ("label", "IK Handle Tool") in log and ("prop", "Solver enable", True) in log
    finally:
        tsu.forget()
