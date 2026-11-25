"""Parity round 14c: Select > Components NURBS / vertex face masks, play / Playback, Delete Bookmark, Hypershade
delete and select by type, bake sets, the image plane node, Archive Scene, Camera-based UVs, Update Snapshot,
cluster on curve CVs, the stereo camera rig, Deform > ShrinkWrap edits, Toon fill outColor and Reverse Surfaces.
Values from Maya 2027.3 (parity 2456-2533)."""

import os
import tempfile
import zipfile
from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-3):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def test_select_component_masks():
    _new()
    cmds.sphere(n="ns")
    cmds.select("ns")
    cmds.SelectVertexFaceMask()
    assert cmds.selectType(q=True, polymeshVtxFace=True)
    assert not cmds.selectType(q=True, polymeshVertex=True)
    assert cmds.selectMode(q=True, component=True)
    assert cmds.ls(sl=True) == []
    cmds.SelectCVsMask()
    assert cmds.selectType(q=True, controlVertex=True) and cmds.selectType(q=True, polymeshVertex=True)
    cmds.SelectHullsMask()
    assert cmds.selectType(q=True, hull=True) and not cmds.selectType(q=True, controlVertex=True)
    cmds.SelectCurvePointsMask()
    assert cmds.selectType(q=True, curveParameterPoint=True) and cmds.selectType(q=True, surfaceParameterPoint=True)
    cmds.SelectSurfacePointsMask()
    assert cmds.selectType(q=True, surfaceParameterPoint=True) and not cmds.selectType(q=True, controlVertex=True)
    cmds.selectMode(object=True)


def test_play_state():
    _new()
    cmds.PlaybackForward()
    assert cmds.play(q=True, state=True) and cmds.play(q=True, forward=True)
    cmds.PlaybackBackward()
    assert cmds.play(q=True, state=True) and not cmds.play(q=True, forward=True)
    cmds.PlaybackStop()
    assert not cmds.play(q=True, state=True) and not cmds.play(q=True, forward=True)


def test_delete_current_bookmark_needs_a_selected_one():
    _new()
    for nm, s, e in (("bmA", 10, 20), ("bmB", 40, 60)):
        n = cmds.createNode("timeSliderBookmark", n=nm)
        cmds.setAttr(n + ".timeRangeStart", s)
        cmds.setAttr(n + ".timeRangeStop", e)
    cmds.select(clear=True)
    cmds.currentTime(15)
    cmds.DeleteCurrentBookmark()
    assert sorted(cmds.ls(type="timeSliderBookmark")) == ["bmA", "bmB"]


def _shaded_box():
    a = cmds.polyCube(n="box")[0]
    m = cmds.shadingNode("lambert", asShader=True, n="matA")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matASG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets(a, e=True, forceElement=sg)
    t = cmds.shadingNode("checker", asTexture=True, n="chk")
    cmds.connectAttr(t + ".outColor", m + ".color")
    cmds.shadingNode("multiplyDivide", asUtility=True, n="md")
    cmds.shadingNode("reverse", asUtility=True, n="rev")
    return m


def test_hypershade_delete_and_utilities():
    _new()
    m = _shaded_box()
    cmds.select(m)
    cmds.delete()
    assert "matA" not in cmds.ls(materials=True) and cmds.ls(sl=True) == []
    assert sorted(cmds.ls(textures=True)) == ["chk"]
    cmds.select(clear=True)
    cmds.HypershadeSelectUtilities()
    assert sorted(cmds.ls(sl=True)) == ["md", "rev"]
    cmds.HypershadeDeleteAllUtilities()
    assert not cmds.ls(type=["multiplyDivide", "reverse"])


def test_bake_sets():
    _new()
    b = cmds.polySphere(n="ball")[0]
    cmds.select(b)
    cmds.AssignNewSet()
    assert cmds.ls(type="bakeSet") == ["vertexBakeSet1"]
    assert cmds.nodeType("vertexBakeSet1") == "vertexBakeSet"
    assert cmds.sets("vertexBakeSet1", q=True) == ["ballShape"]
    cmds.select(clear=True)
    cmds.HypershadeSelectBakeSets()
    assert cmds.ls(sl=True) == ["vertexBakeSet1"]
    cmds.HypershadeDeleteAllBakeSets()
    assert cmds.ls(type="bakeSet") == []


def test_delete_duplicate_shading_networks():
    _new()
    for i, nm in enumerate(("boxA", "boxB")):
        o = cmds.polyCube(n=nm)[0]
        m = cmds.shadingNode("lambert", asShader=True, n="mat%d" % i)
        cmds.setAttr(m + ".color", 1, 0, 0, type="double3")
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="mat%dSG" % i)
        cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
        cmds.sets(o, e=True, forceElement=sg)
    cmds.HypershadeDeleteDuplicateShadingNetworks()
    assert "mat1" not in cmds.ls(materials=True) and "mat0" in cmds.ls(materials=True)
    for o in ("boxA", "boxB"):
        assert cmds.listConnections(cmds.listRelatives(o, shapes=True)[0], type="shadingEngine")[0] == "mat0SG"


def test_image_plane_shading_node():
    _new()
    n = cmds.shadingNode("imagePlane", asUtility=True)
    assert n == "imagePlaneShape1" and cmds.nodeType(n) == "imagePlane"
    assert cmds.listRelatives(n, parent=True) == ["imagePlane1"]


def test_archive_scene():
    _new()
    cmds.polyCube(n="box")
    d = tempfile.mkdtemp()
    cmds.file(rename=os.path.join(d, "arch.ma"))
    cmds.file(save=True, type="mayaAscii", force=True)
    scene = cmds.file(q=True, sceneName=True)
    cmds.ArchiveScene()
    with zipfile.ZipFile(scene + ".zip") as z:
        assert sorted(z.namelist()) == sorted([os.path.basename(scene), "workspace.mel"])


def test_camera_based_uvs_from_persp():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.setAttr("persp.translate", 5, 4, 6)
    cmds.setAttr("persp.rotate", -30, 40, 0)
    cmds.select(b + ".f[*]")
    cmds.UVCameraBasedProjection()
    assert "polyPlanarProj" in [cmds.nodeType(n) for n in cmds.listHistory(b)]
    uvs = cmds.polyEditUV(b + ".map[*]", q=True)
    assert min(uvs) > -1e-6 and max(uvs) < 1 + 1e-6
    cmds.selectMode(object=True)


def test_update_snapshot_follows_a_key():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(b, at="tx", t=1, v=0)
    cmds.setKeyframe(b, at="tx", t=10, v=9)
    sn = cmds.snapshot(b, startTime=1, endTime=10, increment=3)
    cmds.setKeyframe(b, at="tx", t=10, v=4)
    cmds.select(sn[0])
    cmds.UpdateSnapshot()
    last = cmds.xform("transform1_4.vtx[0]", q=True, ws=True, t=True)
    assert abs(last[0] - 3.5) < 1e-3          # tx 4 at frame 10, vertex 0 at x = -0.5


def test_cluster_on_curve_cvs():
    _new()
    c = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
    assert cmds.ls(c + ".cv[*]") == ["crv.cv[0:3]"]
    assert cmds.ls(c + ".cv[*]", flatten=True) == ["crv.cv[%d]" % i for i in range(4)]
    cmds.select(c)
    cmds.ClusterCurve()
    assert sorted(cmds.ls(type="cluster")) == ["cluster%d" % i for i in range(1, 5)]
    assert cmds.ls(sl=True) == ["cluster4Handle"]


def test_stereo_camera_rig():
    _new()
    res = runner.run("from maya.app.stereo import stereoCameraRig\nr = stereoCameraRig.createStereoCameraRig()",
                     remember=False)
    assert not res.error, res.text
    r = runner._namespace["r"]
    assert r == ["stereoCamera", "stereoCameraLeft", "stereoCameraRight"]
    assert cmds.nodeType("stereoCamera") == "stereoRigTransform"
    assert sorted(cmds.listRelatives(r[0], allDescendents=True, type="camera")) == [
        "stereoCameraCenterCamShape", "stereoCameraLeftShape", "stereoCameraRightShape"]
    assert _close(cmds.getAttr("stereoCameraLeft.translate")[0], (-3.175, 0, 0))
    assert _close(cmds.getAttr("stereoCameraRight.rotate")[0], (0, 0, 0))
    assert cmds.ls(sl=True) == ["stereoCamera"]


def test_runner_rewrites_the_stereo_import():
    text = runner.prepare("from maya.app.stereo import stereoCameraRig\n")
    assert "stereo_camera_rig as stereoCameraRig" in text


def _wrapped():
    s = cmds.polySphere(r=1, sx=12, sy=8, n="target")[0]
    p = cmds.polyPlane(w=3, h=3, sx=4, sy=4, n="wrapped")[0]
    cmds.move(0, 1.5, 0, p)
    cmds.select(p, s)
    cmds.CreateShrinkWrap()
    b = cmds.polyCube(n="box", w=3, h=0.5, d=3)[0]
    return p, s, b, cmds.ls(type="shrinkWrap")[0]


def test_shrink_wrap_target_and_inner_object():
    _new()
    p, s, b, sw = _wrapped()
    assert cmds.listConnections(sw + ".targetGeom", source=True, destination=False) == ["target"]
    assert not cmds.attributeQuery("targetSurfaces", node=sw, exists=True)
    cmds.select(p, b)
    cmds.SetShrinkWrapInnerObject()
    assert cmds.listConnections(sw + ".innerGeom", source=True, destination=False) == ["box"]
    # points are pushed out from the box: the plane above the sphere stays where it is
    assert _close(cmds.xform(p + ".vtx[12]", q=True, ws=True, t=True), (0, 1.5, 0))
    cmds.select(p, b)
    cmds.RemoveShrinkWrapInnerObject()
    # Maya 2027.3 keeps the inner object (GUI and mayapy, parity 2471: cmds_r15c_s_ops.py)
    assert cmds.listConnections(sw + ".innerGeom", source=True, destination=False) == ["box"]
    _new()
    p, s, b, sw = _wrapped()
    cmds.select(p, b)
    cmds.SetShrinkWrapTarget()
    assert cmds.listConnections(sw + ".targetGeom", source=True, destination=False) == ["box"]
    assert _close(cmds.xform(p + ".vtx[12]", q=True, ws=True, t=True), (0, 0.25, 0))


def test_shrink_wrap_add_remove_surfaces():
    _new()
    p, s, b, sw = _wrapped()
    cmds.select(b, s)
    cmds.AddShrinkWrapSurfaces()
    assert sorted(set(cmds.listConnections(sw, source=True, destination=False))) == ["box", "target", "wrapped"]
    assert max(abs(c) for c in cmds.xform(b + ".vtx[0]", q=True, ws=True, t=True)) < 1.0
    cmds.select(b, s)
    cmds.RemoveShrinkWrapSurfaces()
    assert sorted(set(cmds.listConnections(sw, source=True, destination=False))) == ["target", "wrapped"]
    assert _close(cmds.xform(b + ".vtx[0]", q=True, ws=True, t=True), (-1.5, -0.25, 1.5))


def test_toon_fill_out_color_and_reverse_surfaces():
    _new()
    s = cmds.polySphere(n="ball", sx=6, sy=4)[0]
    cmds.select(s)
    cmds.AssignToonShaderRimLight()
    assert _close(cmds.getAttr("rimLightShader.outColor")[0], (1.2, 1.2, 1.2))
    cmds.select(s)
    cmds.ReverseToonObjects()
    cmds.selectMode(object=True)
    import bpy
    assert all(e.use_edge_sharp for e in bpy.data.objects[s].data.edges)


def test_fluids_to_polygons_makes_a_mesh():
    _new()
    cmds.Create3DContainerEmitter()
    f = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]
    cmds.select(f)
    cmds.FluidsToPolygons()
    assert cmds.ls(sl=True) == ["polySurface1"]
    assert cmds.ls(type="mesh") == ["polySurfaceShape1"]
