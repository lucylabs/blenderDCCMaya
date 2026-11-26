"""Mesh > Smooth Proxy as Maya builds it (operators/smooth_proxy.py, command_line/cmds_trax_b_ops.py): the group, the
smoothed second mesh with Maya's numbering and history, the cage's transparent lambert, live update, Toggle Proxy
Display / Both, Remove Subdiv Proxy Mirror, the menu operator. Values from Maya 2027.3 (parity 1950, 1951, 2632,
2929, 2930)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
sp = import_module(kit.MODULE + ".operators.smooth_proxy")

UP_AXIS = 'Y'

# Maya 2027.3: Smooth Proxy of a polyCube at the origin (box1Shape points, Maya's vertex numbering)
CUBE_POINTS = [(-0.2778, -0.2778, 0.2778), (0.2778, -0.2778, 0.2778), (-0.2778, 0.2778, 0.2778),
               (0.2778, 0.2778, 0.2778), (-0.2778, 0.2778, -0.2778), (0.2778, 0.2778, -0.2778),
               (-0.2778, -0.2778, -0.2778), (0.2778, -0.2778, -0.2778), (-0.375, 0.375, 0.0), (0.375, 0.0, -0.375),
               (0.0, -0.375, -0.375), (-0.375, 0.0, -0.375), (0.375, -0.375, 0.0), (-0.375, -0.375, 0.0),
               (0.0, -0.375, 0.375), (0.375, 0.0, 0.375), (0.0, 0.375, 0.375), (-0.375, 0.0, 0.375),
               (0.375, 0.375, 0.0), (0.0, 0.375, -0.375), (0.0, 0.0, 0.5), (0.0, 0.5, 0.0), (0.0, 0.0, -0.5),
               (0.0, -0.5, 0.0), (0.5, 0.0, 0.0), (-0.5, 0.0, 0.0)]


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _proxy():
    b = cmds.polyCube(n="box")[0]
    cmds.select(b)
    cmds.SmoothProxy()
    return b


def _points(shape, n):
    return [tuple(round(c, 4) + 0.0 for c in cmds.pointPosition(f"{shape}.vtx[{i}]", world=True)) for i in range(n)]


def test_subdiv_proxy_builds_maya_nodes():
    _new()
    _proxy()
    assert sorted(t for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side")) == [
        "box", "box1", "boxSmoothProxyGroup"]
    assert cmds.listRelatives("box", parent=True) == ["boxSmoothProxyGroup"]
    assert cmds.listRelatives("box1", parent=True) == ["boxSmoothProxyGroup"]
    assert cmds.polyEvaluate("box1Shape", vertex=True) == 26 and cmds.polyEvaluate("box1Shape", face=True) == 24
    assert _points("box1Shape", 26) == CUBE_POINTS
    assert cmds.ls(type="polySmoothProxy") == ["polySmoothProxy1"]
    cage = bpy.data.objects["box"]
    mat = cage.data.materials[0]
    assert mat.name == "lambert2", "the cage's new transparent lambert"
    assert abs(cmds.getAttr("lambert2.transparency")[0][0] - 0.75) < 1e-6
    assert {o.name for o in bpy.context.selected_objects} == {"box", "box1"}


def test_smooth_side_follows_the_cage():
    _new()
    b = _proxy()
    cmds.move(0, 0.5, 0, b + ".vtx[3]", relative=True)
    bpy.context.view_layer.update()
    # Maya 2027.3 (parity 2930): the smooth corner moves up with its cage vertex (the smooth side has its own
    # transform: scaling the cage afterwards leaves it)
    assert [round(v, 4) for v in cmds.pointPosition("box1.vtx[3]", world=True)] == [0.2778, 0.4861, 0.2778]
    cmds.scale(1, 2, 1, b)
    assert [round(v, 4) for v in cmds.pointPosition("box1.vtx[3]", world=True)] == [0.2778, 0.4861, 0.2778]


def test_toggle_and_both_proxy_display():
    _new()
    _proxy()
    cmds.select("box1")
    cmds.ToggleProxyDisplay()
    assert {s: cmds.getAttr(s + ".visibility") for s in ("boxShape", "box1Shape")} == {"boxShape": True,
                                                                                       "box1Shape": False}
    assert cmds.getAttr("box1.visibility") is True, "the transform's own Visibility is untouched"
    assert cmds.ls(sl=True) == ["box1"], "Maya keeps the transform selected"
    cmds.select("box1")
    cmds.BothProxySubdivDisplay()
    assert cmds.getAttr("boxShape.visibility") and cmds.getAttr("box1Shape.visibility")
    cmds.select("box")
    cmds.ToggleProxyDisplay()
    cmds.ToggleProxyDisplay()
    assert {s: cmds.getAttr(s + ".visibility") for s in ("boxShape", "box1Shape")} == {"boxShape": True,
                                                                                       "box1Shape": False}


def test_remove_subdiv_proxy_mirror():
    _new()
    b = _proxy()
    cmds.move(1, 0, 0, b)
    cmds.select(b)
    cmds.UnmirrorSmoothProxy()
    # parity 2632: the cage plus its copy mirrored across its +X side, the smooth side and the history gone
    assert sorted(t for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side")) == [
        "box", "boxSmoothProxyGroup"]
    assert cmds.polyEvaluate("boxShape", vertex=True) == 16 and cmds.polyEvaluate("boxShape", face=True) == 12
    assert round(cmds.pointPosition("boxShape.vtx[8]", world=True)[0], 4) == 2.5


def test_menu_operator_makes_the_same_proxy():
    _new()
    b = cmds.polyCube(n="box")[0]
    ob = bpy.data.objects[b]
    for o in bpy.context.scene.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    assert bpy.ops.allset.smooth_proxy(action='CREATE') == {'FINISHED'}
    smooth = sp.smooth_of(ob)
    assert smooth is not None and smooth.name == "box1" and len(smooth.data.vertices) == 26
    for o in bpy.context.scene.objects:
        o.select_set(o is smooth)
    bpy.context.view_layer.objects.active = smooth
    assert bpy.ops.allset.smooth_proxy(action='TOGGLE') == {'FINISHED'}
    assert not sp.shape_visible(smooth) and sp.shape_visible(ob)
    for o in bpy.context.scene.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    assert bpy.ops.allset.smooth_proxy(action='BOTH') == {'FINISHED'}
    assert sp.shape_visible(smooth) and sp.shape_visible(ob)
