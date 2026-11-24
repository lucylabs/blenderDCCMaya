"""maya.cmds look-alike, parity round 6 (command_line/cmds_r6a_ops.py and small fixes): Chamfer Vertices, Merge to
Center, Target Weld, Average Vertices, polyMoveFacet's default pivot, symmetricModelling, Duplicate input
connections' shared curve and Deform > Texture's handle. The expected values are Maya 2027's (parity goldens 836,
837, 839, 845, 1145, 1513, 1537)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    a, b = list(a), list(b)
    assert len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b)), (a, b)


def test_chamfer_vertex_numbering():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.select(c + ".vtx[0]")
    cmds.ChamferVertex()
    assert cmds.polyEvaluate(c, v=True, f=True) == {"vertex": 10, "face": 7}
    _close(cmds.pointPosition(c + ".vtx[7]"), (-0.25, -0.5, 0.5))
    _close(cmds.pointPosition(c + ".vtx[9]"), (-0.5, -0.5, 0.25))
    assert cmds.ls(sl=True) == ["polyChamfer1"]


def test_merge_to_center_and_target_weld():
    _new()
    c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
    cmds.select(c + ".vtx[0:2]")
    cmds.MergeToCenter()
    assert cmds.polyEvaluate(c, v=True) == 24
    assert cmds.ls(sl=True) == ["box.vtx[0]"]
    _new()
    g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
    assert cmds.polyMergeVertex(g + ".vtx[0]", g + ".vtx[1]", am=True, mergeToComponents=g + ".vtx[1]") == \
        ["polyMergeVert1"]
    assert cmds.polyEvaluate(g, v=True) == 24
    _close(cmds.pointPosition(g + ".vtx[0]"), (-1, 0, 2))


def test_average_vertex_node():
    _new()
    c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
    assert cmds.polyAverageVertex(c + ".vtx[*]", iterations=10) == ["polyAverageVertex1"]


def test_move_facet_default_pivot_is_origin():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.polyMoveFacet(c + ".f[1]", localTranslateZ=0.5, scaleX=0.5, scaleY=0.5, scaleZ=0.5)
    _close(cmds.pointPosition(c + ".vtx[2]"), (-0.25, 0.5, 0.25))


def test_symmetric_modelling():
    _new()
    cmds.symmetricModelling(symmetry=True, about="object", axis="x")
    assert cmds.symmetricModelling(q=True, symmetry=True) is True
    assert cmds.symmetricModelling(q=True, about=True) == "object"
    assert cmds.symmetricModelling(q=True, axis=True) == "x"
    cmds.symmetricModelling(symmetry=False)
    assert cmds.symmetricModelling(q=True, symmetry=True) is False


def test_duplicate_input_connections_shares_curve():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (10, 5)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    d = cmds.duplicate(c, rr=True, ic=True)
    assert cmds.listConnections(d[0] + ".translateX") == ["box_translateX"]
    assert cmds.listConnections(c + ".translateX") == ["box_translateX"]


def test_texture_deformer_handle():
    _new()
    c = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
    cmds.select(c)
    cmds.CreateTextureDeformer()
    assert cmds.ls(type="textureDeformer") == ["textureDeformer1"]
    assert cmds.nodeType("textureDeformerHandle1") == "textureDeformerHandle"
    assert cmds.ls(sl=True) == ["textureDeformer1"]
