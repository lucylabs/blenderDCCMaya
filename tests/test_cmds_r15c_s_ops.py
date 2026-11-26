"""Parity round 15c (batch-16 surfaces / modify / deform rows): Edit Point / Isoparm masks, Hide Unselected CVs, surface
isoparm picks with Break / Smooth Tangent, Move Seam (curve and surface), Attach Without Moving, Set NURBS
Tessellation, deformer -type jiggle, Wire Add Holder, ShrinkWrap Remove Target, containerPublish / Unpublish Node.
Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def test_edit_point_and_isoparm_masks():
    _new()
    cmds.sphere(n="ns")
    cmds.select("ns")
    cmds.SelectPointsMask()
    assert [cmds.selectType(q=True, **{k: True}) for k in ("editPoint", "controlVertex", "curveParameterPoint")] \
        == [True, False, False]                                                                  # row 2603
    assert cmds.selectMode(q=True, component=True) is True
    cmds.SelectLinesMask()
    assert [cmds.selectType(q=True, **{k: True}) for k in ("isoparm", "hull", "editPoint")] == [True, False, False]
    cmds.SelectCVsMask()
    assert cmds.selectType(q=True, isoparm=True) is False


def test_hide_unselected_cvs_and_show():
    _new()
    s = cmds.sphere(n="ns")[0]
    cmds.select(s + ".cv[0][0]", s + ".cv[1][1]")
    cmds.HideUnselectedCVs()
    assert cmds.ls(sl=True, flatten=True) == ["ns.cv[0][0]", "ns.cv[1][1]"]                     # row 2628
    cmds.select(s)
    cmds.ShowSurfaceCVs()
    import bpy
    assert not any(p.hide for p in bpy.data.objects["ns"].data.splines[0].points)              # row 2629


def test_isoparm_pick_break_and_smooth_tangent():
    _new()
    s = cmds.nurbsPlane(n="surf", w=2, u=2, v=2)[0]
    cmds.select(s + ".u[0.5]")
    assert cmds.ls(sl=True) == ["surf.u[0.5]"]
    cmds.BreakTangent()
    assert (cmds.getAttr(s + ".spansU"), cmds.getAttr(s + ".spansV")) == (4, 2)                  # row 2640
    assert len(cmds.ls(s + ".cv[*][*]", flatten=True)) == 35
    assert cmds.ls(sl=True) == ["surf.u[0.5]"]
    _new()
    s = cmds.nurbsPlane(n="surf", w=2, u=2, v=2)[0]
    cmds.select(s + ".u[0.5]")
    cmds.SmoothTangent()
    assert (cmds.getAttr(s + ".spansU"), cmds.getAttr(s + ".spansV")) == (2, 2)                  # row 2641


def test_move_seam_curve_and_surface():
    _new()
    c = cmds.circle(n="ring", nr=(0, 1, 0))[0]
    cmds.select(c + ".u[2]")
    cmds.MoveCurveSeam()
    got = [[round(v, 4) + 0.0 for v in p] for p in cmds.getAttr(c + ".cv[*]")]
    # Maya keeps the move as tweaks over the circle's history (GUI Maya, row 2637)
    assert got[0] == [-1.5672, 0.0, 0.0] and got[1] == [-1.1082, 0.0, 1.1082]
    assert cmds.ls(sl=True) == []
    _new()
    s = cmds.sphere(n="ns")[0]
    cmds.select(s + ".v[2]")
    cmds.MoveSurfaceSeam()
    assert all(abs(x) < 1e-6 for p in cmds.getAttr(s + ".cv[0][*]") for x in p)                 # row 2638
    assert cmds.getAttr(s + ".minMaxRangeU")[0] == (0.0, 4.0) or \
        tuple(cmds.getAttr(s + ".minMaxRangeU")[0]) == (0.0, 4.0)


def test_attach_without_moving():
    _new()
    a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]
    b = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]
    cmds.move(2.5, 0, 0, b)
    cmds.select(a + ".u[1]", b + ".u[0]")
    cmds.AttachSurfaceWithoutMoving()
    assert len(cmds.ls(type="nurbsSurface")) == 2                                                # row 2639
    assert cmds.ls(sl=True) == []


def test_nurbs_tessellation_setup():
    _new()
    s = cmds.sphere(n="ns")[0]
    sh = cmds.listRelatives(s, shapes=True)[0]
    assert cmds.getAttr(sh + ".modeU") == 3
    cmds.select(s)
    cmds.PerformTessellationSetup()
    assert [cmds.getAttr(sh + "." + a) for a in ("modeU", "numberU", "modeV", "numberV", "useChordHeight",
                                                  "useChordHeightRatio")] == [1, 7, 1, 13, True, False]   # row 2742
    cmds.setAttr(sh + ".numberU", 5)
    assert cmds.getAttr(sh + ".numberU") == 5


def test_jiggle_deformer_and_disk_cache():
    _new()
    b = cmds.polyCube(n="box")[0]
    assert cmds.deformer(b, type="jiggle") == ["jiggle1"]
    cmds.select(b)
    cmds.CreateDiskCache()
    assert cmds.ls(type="diskCache") == [] and cmds.ls(type="jiggle") == ["jiggle1"]            # row 2643


def test_wire_add_holder():
    _new()
    p = cmds.polyPlane(n="pl", w=4, h=4, sx=8, sy=8)[0]
    w = cmds.curve(n="wireC", d=1, p=[(-2, 0, 0), (2, 0, 0)])
    h = cmds.curve(n="holdC", d=1, p=[(-2, 0, 1), (2, 0, 1)])
    wd = cmds.wire(p, w=w)[0]
    cmds.select(w, h)
    cmds.AddHolder()
    assert cmds.listConnections(wd + ".baseWire", source=True, destination=False) == ["wireCBaseWire"]  # 2644
    assert cmds.wire(wd, q=True, holder=True) == ["holdC"]
    assert cmds.ls(sl=True) == ["wireC", "holdC"]


def test_shrinkwrap_remove_target_keeps_it():
    _new()
    s = cmds.polySphere(r=1, sx=12, sy=8, n="target")[0]
    p = cmds.polyPlane(w=3, h=3, sx=4, sy=4, n="wrapped")[0]
    cmds.move(0, 1.5, 0, p)
    cmds.select(p, s)
    cmds.CreateShrinkWrap()
    sw = cmds.ls(type="shrinkWrap")[0]
    cmds.select(p, s)
    cmds.RemoveShrinkWrapTarget()
    assert cmds.listConnections(sw + ".targetGeom", source=True, destination=False) == ["target"]   # row 2469


def test_container_publish_and_unpublish_node():
    _new()
    a = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    ct = cmds.container(n="asset1", addNode=[a, c])
    cmds.containerPublish(ct, publishNode=("pub", ""))
    cmds.containerPublish(ct, bindNode=("pub", a))
    assert cmds.containerPublish(ct, q=True, publishNode=True) == ["pub"]     # names only (Maya 2027.3, mayapy)
    assert cmds.containerPublish(ct, q=True, bindNode=True) == ["pub", "box"]
    cmds.select(a)
    cmds.UnpublishNode()
    assert cmds.containerPublish(ct, q=True, publishNode=True) is None                         # row 2616
    assert cmds.containerPublish(ct, q=True, bindNode=True) is None
