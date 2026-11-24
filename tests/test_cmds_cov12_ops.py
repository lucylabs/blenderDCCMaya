"""Parity coverage batch 12 (parity scenarios 1800-1984): Hypershade utility / texture node types, Display toggles
kept as Maya display attributes, polyOptions -materialBlend / -colorMaterialChannel, perCameraVisibility, Delete /
Select All by Type runtime commands, time warp, IK handle snap, Assign Favorite Material, wire base, camera and
deformer -name. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def test_new_shading_node_types_and_defaults():
    _new()
    n = cmds.shadingNode("quatSlerp", asUtility=True)
    assert n == "quatSlerp1" and cmds.nodeType(n) == "quatSlerp"
    assert cmds.getAttr(n + ".input1QuatW") == 1.0 and cmds.getAttr(n + ".angleInterpolation") == 0   # row 1818
    m = cmds.shadingNode("inverseMatrix", asUtility=True)
    assert cmds.getAttr(m + ".inputMatrix") == [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0,
                                                 0.0, 0.0, 0.0, 1.0]                                 # row 1826
    t = cmds.shadingNode("cloth", asTexture=True)
    assert abs(cmds.getAttr(t + ".uWidth") - 0.75) < 1e-6                                           # row 1851
    d = cmds.shadingNode("negateDL", asUtility=True)
    assert cmds.nodeType(d) == "negateDL"                                                            # row 1864


def test_logic_nodes_evaluate():
    _new()
    a = cmds.shadingNode("and", asUtility=True)
    cmds.setAttr(a + ".input1", True)
    assert cmds.getAttr(a + ".output") is False
    cmds.setAttr(a + ".input2", True)
    assert cmds.getAttr(a + ".output") is True
    ng = cmds.shadingNode("negate", asUtility=True)
    cmds.setAttr(ng + ".input", 2.5)
    assert abs(cmds.getAttr(ng + ".output") + 2.5) < 1e-6


def test_display_toggles_and_smoothness():
    _new()
    s = cmds.sphere(n="ball")[0]
    shp = cmds.listRelatives(s, shapes=True)[0]
    cmds.select(s)
    cmds.ToggleCVs()
    assert cmds.getAttr(shp + ".dispCV") is True                                                  # row 1877
    cmds.ToggleCVs()
    assert cmds.getAttr(shp + ".dispCV") is False
    cmds.NURBSSmoothnessFine()
    assert cmds.getAttr(shp + ".curvePrecisionShaded") == 4 and cmds.getAttr(shp + ".divisionsU") == 2   # row 1884
    b = cmds.polyCube(n="box")[0]
    cmds.select(b)
    cmds.ToggleRotationPivots()
    assert cmds.getAttr(b + ".displayRotatePivot") is True                                        # row 1885


def test_poly_options_material_blend_and_color_channel():
    _new()
    b = cmds.polyCube(n="box")[0]
    shp = cmds.listRelatives(b, shapes=True)[0]
    cmds.select(b)
    assert cmds.getAttr(shp + ".materialBlend") == 0 and cmds.getAttr(shp + ".displayColorChannel") == "Diffuse"
    cmds.polyOptions(materialBlend="modulate2x")
    cmds.polyOptions(colorMaterialChannel="ambientDiffuse")
    assert cmds.getAttr(shp + ".materialBlend") == 6                                               # row 1918
    assert cmds.getAttr(shp + ".displayColorChannel") == "Ambient+Diffuse"                         # row 1908


def test_per_camera_visibility():
    _new()
    b = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    cam = cmds.camera(n="cam")[0]
    cam2 = cmds.camera(n="cam2")[0]
    assert (cam, cam2) == ("cam1", "cam2")                                                         # row 1919
    cmds.perCameraVisibility(b, c, camera=cam, hide=True)
    assert sorted(cmds.perCameraVisibility("-c", cam, "-q", "-hi")) == ["ball", "box"]           # row 1920
    cmds.perCameraVisibility(c, camera=cam, hide=True, remove=True)
    assert cmds.perCameraVisibility("-c", cam, "-q", "-hi") == ["box"]                           # row 1922
    cmds.perCameraVisibility(removeAll=True)
    assert cmds.perCameraVisibility("-c", cam, "-q", "-hi") is None                              # row 1924


def test_delete_all_by_type_runtime_commands():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.expression(s="box.translateY = frame * 0.5;", n="ex1")
    assert cmds.ls(type="expression") == ["ex1"]
    cmds.DeleteAllExpressions()
    assert cmds.ls(type="expression") == []                                                       # row 1925
    cmds.controller(b)
    assert cmds.ls(type="controller") == ["box_tag"]
    cmds.DeleteAllControllers()
    assert cmds.ls(type="controller") == []                                                       # row 1927
    s = cmds.polySphere(n="ball")[0]
    cmds.sculpt(s)
    cmds.select(clear=True)
    cmds.SelectAllSculptObjects()
    assert cmds.ls(sl=True) == ["sculptor1"]                                                       # row 1931
    cmds.DeleteAllSculptObjects()
    assert cmds.ls(type="sculpt") == [] and not cmds.objExists("sculptor1")                      # row 1930


def test_time_warp_ik_snap_and_favorite_material():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
    cmds.AddTimeWarp()
    cmds.select(clear=True)
    cmds.SelectTimeWarp()
    assert cmds.ls(sl=True) == ["timewarp"]                                                        # row 1952
    cmds.EnableTimeWarp()
    assert cmds.getAttr("time1.enableTimewarp") is False                                           # row 1953
    snap = cmds.ikSystem(q=True, snap=True)
    cmds.ToggleIKHandleSnap()
    assert cmds.ikSystem(q=True, snap=True) is (not snap)                                          # row 1955
    cmds.ToggleIKHandleSnap()
    cmds.select(c)
    mat = cmds.createAndAssignShader("phong", '""')
    assert mat == "phong1"
    sg = cmds.listConnections(cmds.listRelatives(c, shapes=True)[0], type="shadingEngine")
    assert sg == ["phong1SG"]                                                                     # row 1960


def test_deformer_name_kept_and_parent_base_wire():
    _new()
    p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]
    c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
    w = cmds.wire(p, wire=c1, n="wire1")[0]
    assert w == "wire1"                                                                            # rows 1946 / 1947
    cmds.select(c1)
    cmds.ParentBaseWire()
    assert cmds.listRelatives(c1, parent=True) == ["c1Wires"]
    assert cmds.listRelatives("c1BaseWire", parent=True) == ["c1Wires"]                          # row 1946
