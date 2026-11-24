"""Parity round 9, part C (batch-11 rows): Display > Hide / Show by type (joints, kinematics, deforming geometry),
Show Last Hidden, PolyDisplayReset, LOD groups, light-linked selection, lightlink -q default sets, Create Texture
Reference Object, UVPin on components, SplitMeshWithProjectedCurve. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _rig():
    box = cmds.polyCube(n="box")[0]
    cmds.cluster(box + ".vtx[0:1]", n="clu")
    cmds.select(clear=True)
    ja = cmds.joint(n="ja", p=(0, 0, 0))
    cmds.joint(n="jb", p=(0, 2, 1))
    jc = cmds.joint(n="jc", p=(0, 4, 0))
    ikh = cmds.ikHandle(n="ikh", sj=ja, ee=jc)[0]
    cmds.select(clear=True)
    return box, ikh


def _vis(*names):
    return [cmds.getAttr(n + ".visibility") for n in names]


def test_hide_show_joints_and_kinematics():
    _new()
    box, ikh = _rig()
    bpy.ops.allset.visibility(action='HIDE_TYPE', kind='JOINTS')
    assert _vis("ja", "jb", "jc", ikh, box) == [False, False, False, True, True]          # parity row 1606
    bpy.ops.allset.visibility(action='SHOW_ALL')
    bpy.ops.allset.visibility(action='HIDE_TYPE', kind='DEFORMING')
    assert _vis(box) == [True]               # a cluster-driven mesh isn't deforming geometry (parity row 1604)
    bpy.ops.allset.visibility(action='HIDE_ALL')
    bpy.ops.allset.visibility(action='SHOW_TYPE', kind='KINEMATICS')
    assert _vis("ja", "jc", ikh, "effector1", box) == [True, True, True, False, False]   # parity row 1619


def test_show_last_hidden_keeps_the_selection_empty():
    _new()
    a = cmds.polyCube(n="a")[0]
    b = cmds.polySphere(n="b")[0]
    cmds.select(a)
    bpy.ops.allset.visibility(action='HIDE')
    cmds.select(b)
    bpy.ops.allset.visibility(action='HIDE')
    bpy.ops.allset.visibility(action='SHOW_LAST')
    assert _vis(a, b) == [False, True] and not cmds.ls(sl=True)                         # parity row 1626


def test_poly_display_reset():
    _new()
    c = cmds.polyCube(n="box")[0]
    s = cmds.listRelatives(c, shapes=True)[0]
    cmds.polyOptions(c, displayBorder=True, displayCenter=True, displayTriangle=True)
    assert cmds.getAttr(s + ".displayBorders")
    cmds.select(c)
    cmds.PolyDisplayReset()
    assert [cmds.getAttr(s + "." + a) for a in ("displayBorders", "displayCenter", "displayTriangles")] == \
        [False, False, False]                                                            # parity row 1708


def test_lod_group_create_and_ungroup():
    _new()
    cs = [cmds.polyCube(n="lod%d" % i)[0] for i in range(3)]
    cmds.select(cs)
    cmds.LevelOfDetailGroup()
    assert cmds.ls(type="lodGroup") == ["LOD_Group_1"] and cmds.ls(sl=True) == ["LOD_Group_1"]
    assert [cmds.listRelatives(c, parent=True) for c in cs] == [["LOD_0"], ["LOD_1"], ["LOD_2"]]   # row 1641
    assert cmds.getAttr("LOD_Group_1.rotateOrder") == 0
    cmds.select("LOD_Group_1")
    cmds.LevelOfDetailUngroup()
    assert cmds.ls(type="lodGroup") == [] and cmds.ls(sl=True) == cs                     # parity row 1642


def test_light_linked_selection_and_default_sets():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polySphere(n="ballB")[0]
    l1 = cmds.pointLight(n="lamp1")
    cmds.lightlink(b=True, light=l1, object=b)
    cmds.select(l1)
    cmds.SelectObjectsIlluminatedByLight()
    assert cmds.ls(sl=True) == [a]                                                       # parity row 1677
    cmds.lightlink(b=True, shadow=True, light=l1, object=b)
    cmds.select(l1)
    cmds.SelectObjectsShadowedByLight()
    assert cmds.ls(sl=True) == [a]                                                       # parity row 1679
    q = cmds.lightlink(q=True, shadow=True, light=l1)
    assert q[-2:] == ["initialParticleSE", "initialShadingGroup"]                        # parity row 1678
    assert "initialShadingGroup" not in cmds.lightlink(q=True, light=l1, sets=False)


def test_texture_reference_object():
    _new()
    s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
    cmds.move(1, 0, 0, s)
    cmds.select(s)
    cmds.CreateTextureReferenceObject()
    assert cmds.ls(sl=True) == ["ball_reference"]
    assert cmds.listRelatives("ball_reference", shapes=True) == ["ballShape_reference"]
    assert cmds.listConnections("ballShape.referenceObject") == ["ball_reference"]      # parity row 1683
    t = cmds.xform("ball_reference", q=True, ws=True, t=True)
    assert max(abs(x - y) for x, y in zip(t, (1, 0, 0))) < 1e-5


def test_uv_pin_on_components_and_split_tool_change_nothing():
    _new()
    p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
    cmds.select(p + ".f[3]")
    cmds.UVPin()
    assert cmds.ls(type="uvPin") == [] and cmds.ls(sl=True) == ["p.f[3]"]               # parity row 1669
    cmds.select(p)
    cmds.SplitMeshWithProjectedCurve()
    assert cmds.polyEvaluate(p, f=True) == 4                                             # parity row 1665
