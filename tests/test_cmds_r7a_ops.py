"""maya.cmds look-alike, parity round 7 (command_line/cmds_r7a_ops.py and small fixes): CutCurve, Symmetrize / FlipMesh /
AddTargetShape / KeyBlendShapeTargetsWeight run from a script, cluster -n naming, Select > Similar on objects,
Select All by Type > Transforms order with joints, and the Alembic writer's Maya pivot ops. The expected values are
Maya 2027's (parity goldens 774, 918, 926, 932, 1143, 1144, 1148, 1468, 1474)."""

import os
import tempfile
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


def test_cut_curve_names_and_selection():
    _new()
    a = cmds.curve(n="crvA", d=1, p=[(-2, 0, 0), (2, 0, 0)])
    b = cmds.curve(n="crvB", d=1, p=[(0, -2, 0), (0, 2, 0)])
    cmds.select(a, b)
    cmds.CutCurve()
    assert sorted(cmds.ls(type="nurbsCurve")) == ["crvAdetachedCurveShape2", "crvBdetachedCurveShape2",
                                                  "curveShape1", "curveShape2"]
    assert cmds.ls(sl=True) == ["crvAdetachedCurve2", "crvA", "crvBdetachedCurve2", "crvB"]


def test_cluster_name_starting_the_word_cluster():
    _new()
    c = cmds.polyCube(n="box")[0]
    assert cmds.cluster(c + ".vtx[0:3]", n="clu") == ["clu", "cluHandle"]
    assert cmds.ls(type="cluster") == ["cluHandleCluster"]
    _new()
    c = cmds.polyCube(n="box")[0]
    assert cmds.cluster(c + ".vtx[0:3]", n="lift") == ["lift", "liftHandle"]
    assert cmds.ls(type="cluster") == ["lift"]


def test_select_similar_objects():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    cmds.polyCube(n="boxB")
    cmds.polySphere(n="ball")
    cmds.spaceLocator(n="loc")
    cmds.select(a)
    cmds.SelectSimilar()
    assert sorted(cmds.ls(sl=True)) == ["ball", "boxA", "boxB"]


def test_select_all_transforms_joints_in_name_order():
    _new()
    cmds.polyCube(n="box")
    cmds.select(clear=True)
    cmds.joint(n="ja", p=(0, 0, 0))
    cmds.select(clear=True)
    cmds.spaceLocator(n="loc")
    cmds.select(clear=True)
    cmds.SelectAllTransforms()
    assert cmds.ls(sl=True) == ["box", "front", "ja", "loc", "persp", "side", "top"]


def test_symmetrize_flip_from_script_change_nothing():
    _new()
    c = cmds.polyCube(n="box", sx=2)[0]
    cmds.move(1, 0.5, 0, c + ".vtx[2]", r=True)
    before = cmds.pointPosition(c + ".vtx[2]")
    cmds.select(c)
    cmds.FlipMesh()
    _close(cmds.pointPosition(c + ".vtx[2]"), before)
    assert cmds.ls(sl=True) == ["box"]
    cmds.select(c + ".vtx[0]")
    cmds.Symmetrize()
    _close(cmds.pointPosition(c + ".vtx[2]"), before)
    assert cmds.ls(sl=True) == []


def test_shape_editor_commands_from_script():
    _new()
    base = cmds.polyCube(n="base")[0]
    tgt = cmds.duplicate(base, n="tgt")[0]
    bs = cmds.blendShape(tgt, base, n="bs1")[0]
    cmds.currentTime(5)
    cmds.select(base)
    cmds.AddTargetShape()
    assert cmds.aliasAttr(bs, q=True) == ["tgt", "weight[0]"]
    cmds.KeyBlendShapeTargetsWeight()
    assert cmds.keyframe(bs, q=True, timeChange=True) is None


def test_abc_group_pivot_round_trip():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.move(3, 0, 0, c)
    g = cmds.group(c, n="grp")
    cmds.setKeyframe(g, attribute="rotateY", t=1, v=0)
    cmds.setKeyframe(g, attribute="rotateY", t=10, v=90)
    path = os.path.join(tempfile.mkdtemp(), "piv.abc")
    cmds.AbcExport(j="-frameRange 1 10 -worldSpace -root |grp -file " + path)
    cmds.delete(g)
    cmds.AbcImport(path, mode="import")
    _close(cmds.getAttr("grp.translate")[0], (0, 0, 0))
    _close(cmds.getAttr("box.translate")[0], (3, 0, 0))
    _close(cmds.xform("grp", q=True, ws=True, rp=True), (3, 0, 0))
    cmds.currentTime(10)
    _close(cmds.xform("box", q=True, ws=True, t=True), (3, 0, 0))
