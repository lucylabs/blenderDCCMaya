"""Parity coverage batch 13 (parity scenarios 2000-2148): workspace, grid, Transfer Attribute Values, Evaluate
Nodes switches, Position Along Curve, deformer weight mirror / export / import, nonLinear -edit, blendShape
-resetTargetDelta, curve colours, time slider bookmarks, polyCrease -q, joint -e -p. Values from Maya 2027.3."""

import os
import tempfile
from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def test_workspace_rules_round_trip():
    _new()
    old = cmds.workspace(q=True, rootDirectory=True)
    with tempfile.TemporaryDirectory() as d:
        cmds.workspace(d, newWorkspace=True)
        cmds.workspace(fileRule=["images", "renders"])
        cmds.workspace(saveWorkspace=True)
        cmds.workspace(d, openWorkspace=True)
        assert cmds.workspace(q=True, rootDirectory=True).rstrip("/").endswith(os.path.basename(d))   # row 2004
        assert cmds.workspace(fileRuleEntry="images") == "renders"                                  # row 2005
        assert os.path.isfile(os.path.join(d, "workspace.mel"))
    cmds.workspace(old.rstrip("/") or ".", newWorkspace=True)


def test_grid_toggle_and_file_modified():
    _new()
    cmds.grid(toggle=False)
    assert cmds.grid(q=True, toggle=True) is False                                                 # row 2046
    cmds.grid(toggle=True)
    assert cmds.grid(q=True, toggle=True) is True
    with tempfile.TemporaryDirectory() as d:
        b = cmds.polyCube(n="box")[0]
        cmds.file(rename=os.path.join(d, "s.ma"))
        cmds.file(save=True, force=True)
        assert cmds.file(q=True, modified=True) is False
        cmds.move(2, 0, 0, b)
        assert cmds.file(q=True, modified=True) is True                                            # row 2002


def test_transfer_values_and_evaluate_switches():
    _new()
    a = cmds.polyCube(n="src")[0]
    b = cmds.polyCube(n="dst")[0]
    cmds.move(1, 2, 3, a)
    cmds.rotate(10, 20, 30, a)
    cmds.select(a, b)
    cmds.TransferAttributeValues()
    assert _close(cmds.getAttr(b + ".translate")[0], (1, 2, 3))                                     # row 2007
    assert _close(cmds.getAttr(b + ".rotate")[0], (10, 20, 30))
    cmds.DisableParticles()
    assert bpy.context.scene.allset_eval.particle is False                                         # row 2008
    cmds.EnableParticles()
    assert bpy.context.scene.allset_eval.particle is True


def test_position_along_curve():
    _new()
    crv = cmds.curve(d=1, p=[(0, 0, 0), (10, 0, 0)], n="crv")
    objs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
    cmds.select(objs + [crv])
    cmds.PositionAlongCurve()
    xs = [cmds.xform(o, q=True, ws=True, t=True)[0] for o in objs]                                  # row 2013
    assert _close(xs, (0.0, 5.0, 10.0))


def _cluster_plane():
    b = cmds.polyPlane(w=4, h=4, sx=4, sy=1, n="pl")[0]
    cl, _hd = cmds.cluster(b, n="cl1")
    cmds.percent(cl, b + ".vtx[0:2]", b + ".vtx[5:7]", v=0.0)
    cmds.percent(cl, b + ".vtx[0]", b + ".vtx[5]", v=0.25)
    return b, cl


def test_mirror_and_export_import_deformer_weights():
    _new()
    b, cl = _cluster_plane()
    shp = cmds.listRelatives(b, shapes=True)[0]
    cmds.copyDeformerWeights(ss=shp, ds=shp, sd=cl, dd=cl, mirrorMode="YZ")
    w = cmds.percent(cl, b + ".vtx[0:9]", q=True, v=True)
    assert _close(w, (1, 1, 0, 1, 1, 1, 1, 0, 1, 1))                                                # row 2017
    _new()
    b, cl = _cluster_plane()
    with tempfile.TemporaryDirectory() as d:
        cmds.deformerWeights("w.xml", export=True, deformer=cl, path=d)
        cmds.percent(cl, b + ".vtx[0:9]", v=1.0)
        cmds.deformerWeights("w.xml", im=True, deformer=cl, path=d)
    w = cmds.percent(cl, b + ".vtx[0:9]", q=True, v=True)
    assert _close(w, (0.25, 0, 0, 1, 1, 0.25, 0, 0, 1, 1))                                          # row 2018


def test_nonlinear_edit_and_reset_target():
    _new()
    b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
    d, _h = cmds.nonLinear(b, type="squash")
    cmds.nonLinear(d, e=True, factor=-0.5)
    assert abs(cmds.getAttr(d + ".factor") + 0.5) < 1e-6                                            # row 2125
    _new()
    base = cmds.polyCube(n="base")[0]
    t = cmds.duplicate(base, n="tgt")[0]
    cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)
    bs = cmds.blendShape(t, base, n="bs1")[0]
    cmds.delete(t)
    cmds.setAttr(bs + ".weight[0]", 1)
    cmds.blendShape(bs, e=True, resetTargetDelta=(0, 0))
    assert _close(cmds.pointPosition(base + ".vtx[2]"), (-0.5, 0.5, 0.5))                           # row 2019


def test_curve_color_and_crease_query():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(b, at="tx", t=1, v=0)
    cmds.setKeyframe(b, at="tx", t=10, v=5)
    cv = cmds.keyframe(b, q=True, name=True)[0]
    assert cmds.getAttr(cv + ".useCurveColor") is False
    cmds.setAttr(cv + ".useCurveColor", 1)
    cmds.setAttr(cv + ".curveColor", 1, 0.5, 0, type="double3")
    assert cmds.getAttr(cv + ".useCurveColor") is True                                              # row 2032
    assert _close(cmds.getAttr(cv + ".curveColor")[0], (1, 0.5, 0))
    cmds.polyCrease(b + ".e[1]", value=2)
    out = cmds.polyCrease(b + ".e[0:2]", q=True, value=True)
    assert _close(out, (-1, 2, -1))                                                                 # row 2095


def test_time_slider_bookmarks():
    _new()
    cmds.playbackOptions(min=1, max=100)
    for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):
        n = cmds.createNode("timeSliderBookmark", n=nm)
        cmds.setAttr(n + ".timeRangeStart", s)
        cmds.setAttr(n + ".timeRangeStop", e)
    assert cmds.ls(type="timeSliderBookmark") == ["bmA", "bmB"]
    assert cmds.nodeType("bmA") == "timeSliderBookmark"
    cmds.currentTime(25)
    cmds.NextTimeSliderBookmark()
    assert cmds.currentTime(q=True) == 40.0                                                         # row 2035
    cmds.currentTime(15)
    cmds.FrameNextTimeSliderBookmark()
    assert cmds.playbackOptions(q=True, min=True) == 40.0 and cmds.currentTime(q=True) == 40.0       # row 2038
    cmds.delete("bmA")
    assert cmds.ls(type="timeSliderBookmark") == ["bmB"]


def test_joint_edit_position_component():
    _new()
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0), n="j1")
    j2 = cmds.joint(p=(0, 4, 0), n="j2")
    nj = cmds.insertJoint(j1)
    cmds.joint(nj, e=True, component=True, p=(0, 2, 1))
    assert _close(cmds.xform(nj, q=True, ws=True, t=True), (0, 2, 1))                               # row 2115
    assert _close(cmds.xform(j2, q=True, ws=True, t=True), (0, 4, 0))
