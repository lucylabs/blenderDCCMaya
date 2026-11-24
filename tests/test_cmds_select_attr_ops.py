"""maya.cmds look-alike: selection (components, -hi, -af, polySelect, polyListComponentConversion), user attributes
(enum, double3, listAttr, attributeQuery -range / -listEnum), Delete by Type flags, duplicate -st / -ilf, rename
``#`` / name cleaning, namespaces, align and curve (command_line/cmds_select_ops.py, cmds_attr_ops.py,
cmds_edit_ops.py). The expected values are Maya 2027's (parity goldens 130-200)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def test_component_selection_and_ls():
    _new()
    plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
    cmds.select(plane + ".f[0:15]")
    assert bpy.context.mode == 'EDIT_MESH'
    assert cmds.ls(sl=True) == [plane + ".f[0:15]"]
    assert len(cmds.ls(sl=True, fl=True)) == 16
    cmds.select(plane + ".f[3]", d=True)
    assert cmds.ls(sl=True) == [plane + ".f[0:2]", plane + ".f[4:15]"]
    assert cmds.ls(sl=True, o=True) == ["pPlaneShape1"]
    cmds.select(plane)                       # an object: back to object mode
    assert bpy.context.mode == 'OBJECT' and cmds.ls(sl=True) == [plane]
    for bad in (lambda: cmds.select(plane + ".vtx[99]"), lambda: cmds.select(plane, bogus=True)):
        try:
            bad()
        except (RuntimeError, TypeError):
            continue
        raise AssertionError("no error")


def test_select_hierarchy_and_add_first():
    _new()
    a, b, c = (cmds.polyCube()[0] for _ in range(3))
    inner = cmds.group(b, c, n="inner")
    outer = cmds.group(a, inner, n="outer")
    cmds.select(outer, hi=True)
    assert cmds.ls(sl=True) == ["outer", "pCube1", "pCubeShape1", "inner", "pCube2", "pCubeShape2", "pCube3",
                                "pCubeShape3"]
    cmds.select("pCube1")
    cmds.select("pCube3", add=True)
    cmds.select("pCube2", af=True)
    assert cmds.ls(sl=True) == ["pCube2", "pCube1", "pCube3"]


def test_poly_select_and_conversion():
    _new()
    plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
    assert cmds.polySelect(plane, edgeLoop=12) == [30, 21, 12, 3]
    assert cmds.ls(sl=True, fl=True) == [f"{plane}.e[{i}]" for i in (3, 12, 21, 30)]
    cyl = cmds.polyCylinder(sx=8, sy=2)[0]
    assert cmds.polySelect(cyl, edgeLoop=8) == [8, 15, 14, 13, 12, 11, 10, 9, 8]
    assert cmds.polySelect(cyl, edgeRing=16) == [16, 8, 0]
    p3 = cmds.polyPlane(w=3, h=3, sx=3, sy=3)[0]
    assert cmds.polySelect(p3, edgeLoop=0) == [0]
    assert cmds.polySelect(p3, edgeBorder=0, ns=True) == [0, 1, 8, 15, 21, 22, 23, 20, 13, 6, 4, 2, 0]
    verts = [f"{p3}.vtx[{i}]" for i in (5, 6, 9, 10)]
    assert cmds.ls(cmds.polyListComponentConversion(verts, fv=True, te=True, internal=True), fl=True) == \
        [f"{p3}.e[{i}]" for i in (9, 10, 12, 16)]
    faces = [f"{plane}.f[{i}]" for i in (5, 6, 9, 10)]
    assert cmds.polyListComponentConversion(faces, ff=True, tv=True, border=True) == \
        [f"{plane}.vtx[6:8]", f"{plane}.vtx[11]", f"{plane}.vtx[13]", f"{plane}.vtx[16:18]"]
    cube = cmds.polyCube()[0]
    assert cmds.polyListComponentConversion(cube + ".f[1]", ff=True, tuv=True) == [cube + ".map[2:5]"]


def test_user_attributes():
    _new()
    cube = cmds.polyCube()[0]
    cmds.addAttr(cube, ln="speed", at="double", min=0, max=10, dv=2.5, k=True)
    assert cmds.attributeQuery("speed", node=cube, range=True) == [0.0, 10.0]
    assert cmds.addAttr(cube + ".speed", q=True, dv=True) == 2.5
    cmds.addAttr(cube, ln="quality", at="enum", en="low:mid:high", k=True)
    cmds.setAttr(cube + ".quality", 2)
    assert cmds.getAttr(cube + ".quality") == 2 and cmds.getAttr(cube + ".quality", asString=True) == "high"
    assert cmds.attributeQuery("quality", node=cube, listEnum=True) == ["low:mid:high"]
    cmds.addAttr(cube, ln="offset", at="double3")
    for ax in "XYZ":
        cmds.addAttr(cube, ln="offset" + ax, at="double", p="offset", k=True)
    cmds.setAttr(cube + ".offset", 1, 2, 3)
    assert cmds.getAttr(cube + ".offset") == [(1.0, 2.0, 3.0)] and cmds.getAttr(cube + ".offsetY") == 2.0
    assert cmds.attributeQuery("offset", node=cube, listChildren=True) == ["offsetX", "offsetY", "offsetZ"]
    assert cmds.listAttr(cube, ud=True) == ["speed", "quality", "offset", "offsetX", "offsetY", "offsetZ"]
    assert cmds.listAttr(cube, k=True)[:4] == ["visibility", "translateX", "translateY", "translateZ"]
    assert cmds.getAttr(cube + ".opposite") is False


def test_delete_flags_duplicate_rename():
    _new()
    loc = cmds.spaceLocator()[0]
    cmds.move(3, 2, 1, loc)
    cube = cmds.polyCube()[0]
    cmds.pointConstraint(loc, cube)
    cmds.delete(cube, constraints=True)
    cmds.move(-1, 0, 0, loc)
    assert [round(v, 4) for v in cmds.getAttr(cube + ".translate")[0]] == [3.0, 2.0, 1.0]
    cmds.setKeyframe(cube, attribute="translateY", t=1, v=2)
    cmds.setKeyframe(cube, attribute="translateY", t=10, v=2)
    cmds.delete(cube, staticChannels=True)
    assert not cmds.keyframe(cube, q=True, keyframeCount=True)
    cmds.select(cube)
    d1 = cmds.duplicate(rr=True)[0]
    cmds.move(2, 0, 0, d1, r=True)
    d2 = cmds.duplicate(st=True)[0]
    assert abs(cmds.getAttr(d2 + ".translateX") - (cmds.getAttr(d1 + ".translateX") + 2)) < 1e-6
    assert cmds.rename(cube, "box#") == "box1" and cmds.rename(d1, "my box") == "my_box"


def test_namespaces_align_curve():
    _new()
    cmds.namespace(add="chr")
    body = cmds.polyCube(n="chr:body")[0]
    cmds.namespace(set="chr")
    c = cmds.polyCube()[0]
    cmds.namespace(set=":")
    d = cmds.polyCube()[0]
    assert [body, c, d] == ["chr:body", "chr:pCube1", "pCube1"]
    assert cmds.namespaceInfo("chr", listNamespace=True) == ["chr:body", "chr:bodyShape", "chr:pCube1",
                                                             "chr:pCubeShape1", "chr:polyCube1"]
    _new()
    a, b, c = (cmds.polyCube()[0] for _ in range(3))
    cmds.move(0, 5, 0, a)
    cmds.move(2, -1, 0, b)
    cmds.align(a, b, y="max", atl=True)
    assert abs(cmds.getAttr(a + ".translateY") + 1.0) < 1e-6      # a's top at the lead b's top
    cmds.move(-4, 0, 0, a)
    cmds.move(5, 0, 0, b)
    cmds.move(3, 0, 0, c)
    cmds.align(a, b, c, x="dist")
    assert abs(cmds.getAttr(c + ".translateX") - 0.5) < 1e-6       # evenly between the outer two
    crv = cmds.curve(d=1, p=[(0, 0, 0), (1, 0, 0), (1, 0, 1)], n="path")
    assert crv == "path" and cmds.getAttr(crv + ".spans") == 2 and cmds.getAttr(crv + ".degree") == 1
    cvs = cmds.getAttr(crv + ".cv[*]")
    assert [[round(v, 5) for v in p] for p in cvs] == [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 0.0, 1.0]], cvs
