"""maya.cmds look-alike: display layers (createDisplayLayer, editDisplayLayerMembers, layer node attributes), sets with
components / -union / -intersection / -subtract, partition, parent -add / -shape of a mesh, xform -q -os -t,
ungroup / duplicate selection, joint keys (command_line/cmds_layers_ops.py, cmds_dag_ops2.py, cmds_dag.py,
cmds_dag_ops.py). The expected values are Maya 2027's (parity goldens 08, 89, 90, 157, 311, 350-360, 406, 549,
550)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _near(a, b, tol=1e-3):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def test_display_layer_from_selection_and_members():
    _new()
    a, b = cmds.polyCube()[0], cmds.polyCube()[0]
    cmds.polySphere()
    cmds.select(a, b)
    lay = cmds.createDisplayLayer(name="propsLayer", number=1)
    assert lay == "propsLayer"
    assert sorted(cmds.editDisplayLayerMembers(lay, query=True)) == ["pCube1", "pCube2", "pCubeShape1",
                                                                     "pCubeShape2"]
    assert cmds.ls(sl=True) == ["pCube1", "pCube2"]           # the selection stays
    assert cmds.ls(type="displayLayer") == ["defaultLayer", "propsLayer"]
    assert cmds.nodeType(lay) == "displayLayer" and cmds.objExists(lay)
    assert cmds.listConnections(b + ".drawOverride", type="displayLayer") == [lay]
    cmds.editDisplayLayerMembers("defaultLayer", b, noRecurse=True)
    assert cmds.listConnections(b + ".drawOverride", type="displayLayer") is None
    assert cmds.editDisplayLayerMembers(lay, query=True) == ["pCube1", "pCubeShape1"]


def test_display_layer_attributes_and_delete():
    _new()
    a, b = cmds.polyCube()[0], cmds.polyCube()[0]
    cmds.select(a)
    lay = cmds.createDisplayLayer(name="hiddenLayer")
    cmds.setAttr(lay + ".visibility", 0)
    assert cmds.getAttr(lay + ".visibility") is False and cmds.getAttr(a + ".visibility")
    assert cmds.ls(sl=True) == [a]                            # Maya keeps a hidden member selected
    cmds.setAttr(lay + ".displayType", 2)
    cmds.setAttr(lay + ".hideOnPlayback", 1)
    assert (cmds.getAttr(lay + ".displayType"), cmds.getAttr(lay + ".hideOnPlayback")) == (2, True)
    cmds.select(b)
    tmp = cmds.createDisplayLayer(name="tmpLayer")
    cmds.delete(tmp)
    assert cmds.ls(type="displayLayer") == ["defaultLayer", "hiddenLayer"] and cmds.objExists(b)


def test_layer_recursion_and_history():
    _new()
    c = cmds.polyCube()[0]
    cmds.delete(c, constructionHistory=True)
    grp = cmds.group(c, n="grp")
    lay = cmds.createDisplayLayer(grp, name="L", noRecurse=False)
    assert sorted(cmds.editDisplayLayerMembers(lay, q=True)) == ["grp", "pCube1", "pCubeShape1"]
    assert cmds.listHistory(c, pruneDagObjects=True) == ["L"]  # a shape without history lists its layer


def test_component_sets_and_set_queries():
    _new()
    cube = cmds.polyCube()[0]
    f = cmds.sets(cube + ".f[0:2]", name="faceSet")
    cmds.sets(cube + ".f[5]", add=f)
    v = cmds.sets(cube + ".vtx[0]", name="vtxSet")
    assert cmds.sets(f, q=True) == ["pCube1.f[0:2]", "pCube1.f[5]"]
    assert cmds.sets(v, q=True) == ["pCube1.vtx[0]"]
    a, b, c = (cmds.polyCube()[0] for _ in range(3))
    s1 = cmds.sets(a, b, name="setOne")
    s2 = cmds.sets(b, c, name="setTwo")
    assert sorted(cmds.sets(s1, union=s2)) == [a, b, c]
    assert cmds.sets(s1, intersection=s2) == [b]
    assert cmds.sets(s1, subtract=s2) == [c]
    p = cmds.partition(s1, name="partition1")
    assert cmds.partition(p, q=True) == [s1] and cmds.nodeType(p) == "partition"
    try:
        cmds.partition(s2, add=p)                             # shares pCube3 with setOne
    except RuntimeError:
        pass
    else:
        raise AssertionError("no error")


def test_parent_add_instance_and_shape():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.group(c, n="g1")
    g2 = cmds.group(empty=True, n="g2")
    cmds.move(5, 0, 0, g2)
    cmds.parent("g1|box", g2, add=True)
    assert sorted(cmds.listRelatives("g1|box", allParents=True)) == ["g1", "g2"]
    assert cmds.ls("box", long=True) == ["|g1|box"]
    assert _near(cmds.xform("g2|box", q=True, ws=True, t=True), (5, 0, 0))
    a = cmds.polyCube(n="boxA")[0]
    shp = cmds.listRelatives(a, shapes=True)[0]
    holder = cmds.group(empty=True, n="holder")
    cmds.move(0, 3, 0, holder)
    cmds.parent(shp, holder, relative=True, shape=True)
    assert cmds.listRelatives(a, shapes=True) is None
    assert cmds.listRelatives(holder, shapes=True) == ["boxAShape"]
    assert _near(cmds.exactWorldBoundingBox(holder), (-0.5, 2.5, -0.5, 0.5, 3.5, 0.5))


def test_xform_object_space_and_selection_rules():
    _new()
    box = cmds.polyCube(n="box")[0]
    ball = cmds.polySphere()[0]
    cmds.move(5, 0, 0, box)
    cmds.move(0, 3, 0, ball)
    grp = cmds.group(box, ball)
    cmds.move(0, 0, 2, grp)
    cmds.rotate(0, 45, 0, grp)
    cyl = cmds.polyCylinder()[0]
    cmds.move(1, 1, 1, cyl)
    cmds.parent(cyl, box)
    assert _near(cmds.xform(cyl, q=True, os=True, t=True), (-3.1945, 1, 0.9445))
    _new()
    a, b = cmds.polyCube()[0], cmds.polyCube()[0]
    cmds.duplicate(a)                                        # a not selected: the selection stays
    assert cmds.ls(sl=True) == [b]
    inner = cmds.group(a, n="inner")
    cmds.group(inner, n="outer")
    cmds.ungroup(inner)                                      # the group wasn't selected: nothing is
    assert cmds.ls(sl=True) == []


def test_joint_set_keyframe():
    _new()
    cmds.select(clear=True)
    cmds.joint(p=(0, 0, 0))
    j2 = cmds.joint(p=(0, 2, 0))
    cmds.setKeyframe(j2, at="rotateZ", t=1, v=0)
    cmds.setKeyframe(j2, at="rotateZ", t=20, v=45)
    scene = bpy.context.scene
    scene.frame_set(20)
    assert abs(cmds.getAttr(j2 + ".rotateZ") - 45) < 1e-3
    scene.frame_set(1)
    assert abs(cmds.getAttr(j2 + ".rotateZ")) < 1e-3
