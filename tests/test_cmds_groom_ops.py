"""XGen Interactive Groom on hair Curves (tag groom): xgmCreateSplineDescription, its base / scale / sculpt nodes,
modifiers (Scale, Cut, Displacement, mute), Rebuild, density scale, Curve to Spline, Convert to Polygons, delete, the
legacy xgenm API and the Generate menu operators. Values from Maya 2027.3 (parity 4000-4058)."""

from importlib import import_module

import bpy
import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
groom = import_module(kit.MODULE + ".command_line.cmds_groom_ops")
xg = import_module(kit.MODULE + ".command_line.xgenm_api")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _groom(**kw):
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
    args = dict(name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
    args.update(kw)
    return plane, cmds.xgmCreateSplineDescription(plane, **args)


def _splines(name="groom"):
    ob = bpy.data.objects[name]
    cv = ob.data
    pts = [groom._to_maya(ob.matrix_world @ p.position) for p in cv.points]
    return [pts[c.first_point_index:c.first_point_index + c.points_length] for c in cv.curves]


def _lengths(name="groom"):
    return sorted(round(sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2) ** 0.5
                            for a, b in zip(sp, sp[1:])), 4) for sp in _splines(name))


def _add(typ, **attrs):
    mod = cmds.createNode(typ)
    cmds.connectAttr("sculpt.outSplineData", mod + ".inSplineData")
    cmds.connectAttr(mod + ".outSplineData", "groom_Shape.inSplineData", force=True)
    for k, v in attrs.items():
        cmds.setAttr(mod + "." + k, v)
    return mod


def test_create_description_nodes_and_splines():
    plane, desc = _groom()
    assert desc == "|groom|groom_Shape"                                                           # row 4001
    assert cmds.xgmSplineQuery("groom_Shape", splineCount=True) == 4      # 0.04 x 100 cm2
    assert cmds.nodeType("groom_Shape") == "xgmSplineDescription"
    assert cmds.listHistory("groom_Shape") == ["groom_Shape", "sculpt", "scale", "groom_base", "pPlaneShape1",
                                               "polyPlane1"]
    assert [cmds.nodeType(n) for n in ("groom_base", "scale", "sculpt")] == [
        "xgmSplineBase", "xgmModifierScale", "xgmModifierSculpt"]
    assert cmds.getAttr("groom_base.initLength") == 2.0 and cmds.getAttr("groom_base.cvCount") == 5
    assert cmds.getAttr("groom_base.resolution") == [(3.0,)]
    assert cmds.getAttr("groom_Shape.width") == 0.1
    sps = _splines()
    assert all(len(sp) == 5 for sp in sps)
    for sp in sps:       # straight along the plane normal (+Y), CVs 0.5 apart
        assert all(abs(p[0] - sp[0][0]) < 1e-5 and abs(p[2] - sp[0][2]) < 1e-5 for p in sp)
        assert [round(p[1] - sp[0][1], 4) for p in sp] == [0.0, 0.5, 1.0, 1.5, 2.0]
        assert -5 <= sp[0][0] <= 5 and -5 <= sp[0][2] <= 5
    assert cmds.ls(sl=True) == ["groom"]
    assert cmds.xgmSplineQuery(listSplineDescriptions=True) == ["groom"]
    assert cmds.xgmSplineQuery("groom_Shape", listBoundMeshes=True) == ["|pPlane1|pPlaneShape1"]
    assert cmds.xgmSplineQuery("groom_Shape", isSplineDescription=True) is True
    assert cmds.xgmSplineQuery(plane, isSplineDescription=True) is False
    assert cmds.ls(type="hairPhysicalShader") == ["hairPhysicalShader1"]


def test_create_without_hair_and_name_rules():
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
    cmds.xgmCreateSplineDescription(plane, name="groom", density=1.0, length=2.0)                 # row 4005
    assert cmds.xgmSplineQuery("groom_Shape", splineCount=True) == 0
    assert cmds.getAttr("groom_base.initLength") == 1.0     # Maya leaves the base at its defaults
    second = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.02, cvCount=4,
                                             createDefaultHair=True)                                  # row 4008
    assert second == "|groom1|groom1_Shape"
    assert sorted(cmds.ls(type="xgmModifierScale")) == ["scale", "scale1"]
    for bad in (dict(density=1.0), dict(name="x", cvCount=3, createDefaultHair=True)):
        try:
            cmds.xgmCreateSplineDescription(plane, **bad)
        except RuntimeError:
            continue
        raise AssertionError("refused in Maya: %s" % bad)


def test_density_rounding_and_world_area():
    _new()
    plane = cmds.polyPlane(w=3, h=7, sx=2, sy=2)[0]
    cmds.xgmCreateSplineDescription(plane, name="groom", density=0.33, length=1.0, cvCount=4, generatorSeed=1,
                                    createDefaultHair=True)                                           # row 4003
    assert cmds.xgmSplineQuery("groom_Shape", splineCount=True) == 7      # 6.93 -> 7
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
    cmds.scale(2, 1, 1, plane)
    cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, createDefaultHair=True)       # row 4007
    assert cmds.xgmSplineQuery("groom_Shape", splineCount=True) == 8


def test_scale_cut_displacement_mute():
    _groom()
    cmds.setAttr("scale.scale", 0.5)                                                                  # row 4016
    assert _lengths() == [1.0] * 4
    cmds.setAttr("scale.mask", 0.5)                                                                   # row 4018
    assert _lengths() == [0.5] * 4
    cmds.setAttr("scale.mute", True)                                                                  # row 4037
    assert _lengths() == [2.0] * 4
    _groom()
    cut = _add("xgmModifierCut", amount=0.5)                                                          # row 4019
    assert cmds.ls(sl=True) == [cut]           # Maya selects the new node
    assert _lengths() == [1.5] * 4
    assert [round(p[1], 4) for p in _splines()[0]] == [0.0, 0.375, 0.75, 1.125, 1.5]
    cmds.setAttr(cut + ".cutMode", 1)                                                                 # row 4021
    assert _lengths() == [1.8] * 4
    cmds.setAttr(cut + ".percentage", 50.0)                                                           # row 4020
    assert _lengths() == [1.0] * 4
    cmds.setAttr(cut + ".cutMode", 0)
    cmds.setAttr(cut + ".redistributingCV", False)                                                    # row 4022
    assert [round(p[1], 4) for p in _splines()[0]] == [0.0, 0.5, 1.0, 1.5, 1.5]
    cmds.setAttr(cut + ".redistributingCV", True)
    cmds.setAttr(cut + ".amount", 1.9)
    cmds.setAttr(cut + ".minRemainLength", 0.5)                                                       # row 4023
    assert _lengths() == [0.5] * 4
    cmds.setAttr(cut + ".minRemainLength", 0.0)
    cmds.setAttr(cut + ".amount", 3.0)                                                                # row 4024
    assert _lengths() == [0.0] * 4
    _groom()
    _add("xgmModifierDisplacement", displacement=0.25, offset=0.5, scale=2.0)                         # row 4027
    assert all(round(sp[0][1], 4) == 1.5 for sp in _splines())
    assert cmds.listHistory("groom_Shape")[:2] == ["groom_Shape", "xgmModifierDisplacement1"]


def test_baked_base_rebuild_and_density_scale():
    _groom()
    cmds.setAttr("groom_base.initLength", 3.0)                                                        # row 4015
    assert _lengths() == [2.0] * 4
    cmds.xgmRebuildSplineDescription("groom_Shape", cvCount=8)                                        # row 4010
    assert {len(sp) for sp in _splines()} == {8} and cmds.getAttr("groom_base.cvCount") == 8
    try:
        cmds.xgmRebuildSplineDescription("groom_Shape", cvCount=3)
        raise AssertionError("fewer than 4 CVs is refused")
    except RuntimeError:
        pass
    cmds.xgmSplineBaseDensityScaleChangeCmd("groom_base", value=2.0)                                  # row 4012
    assert cmds.xgmSplineQuery("groom_Shape", splineCount=True) == 8
    assert cmds.getAttr("groom_base.densityMultiplier") == 2.0


def test_curve_to_spline():
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
    c1 = cmds.curve(p=[(1, 0, 1), (1, 1, 1), (1.5, 2, 1), (2, 3, 1)], d=3)
    c2 = cmds.curve(p=[(-2, 0, -2), (-2, 1, -2.5), (-2, 2, -3)], d=1)
    cmds.xgmCreateSplineDescription(plane, name="groom", cvCount=5)
    c2s = cmds.createNode("xgmCurveToSpline")                                                         # row 4042
    cmds.connectAttr(cmds.listRelatives(c1, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[0]")
    cmds.connectAttr(cmds.listRelatives(c2, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[1]")
    cmds.connectAttr("groom_base.outMeshData", c2s + ".inMeshData")
    cmds.connectAttr("sculpt.outSplineData", c2s + ".inSplineData")
    cmds.connectAttr(c2s + ".outSplineData", "groom_Shape.inSplineData", force=True)
    sps = sorted(_splines(), key=lambda sp: sp[0][0])
    assert [[round(c, 4) for c in p] for p in sps[1]] == [[1, 0, 1], [1, 1, 1], [1.5, 2, 1], [2, 3, 1]]
    assert [[round(c, 4) for c in p] for p in sps[0]] == [[-2, 0, -2], [-2, 0.6667, -2.3333],
                                                          [-2, 1.3333, -2.6667], [-2, 2, -3]]
    assert cmds.listHistory("groom_Shape")[:5] == ["groom_Shape", c2s, "time1", "groom_base", "pPlaneShape1"]


def test_convert_to_polygons_and_delete():
    _groom()
    cmds.select("groom")
    cmds.xgmSplineGeometryConvert("groom_Shape", createGuideJoints=False, createStripJoints=False,
                                  autoBindSkin=False)                                                 # row 4039
    assert cmds.polyEvaluate("polySurface1", vertex=True, face=True) == {"vertex": 40, "face": 16}
    assert bpy.data.objects["polySurface1"].parent.name == "groom_convert"
    assert cmds.ls(sl=True) == ["polySurface1"]
    cmds.xgmSplineGeometryConvert("groom_Shape", combineMesh=False, createGuideJoints=False,
                                  createStripJoints=False)                                            # row 4040
    assert len([o for o in bpy.data.objects if o.parent is not None and o.parent.name == "groom_convert1"]) == 4
    cmds.delete("groom")                                                                              # row 4014
    assert cmds.ls(type="xgmSplineBase") == [] and cmds.ls(type=["xgmModifierScale", "xgmModifierSculpt"]) == []
    assert cmds.xgmSplineQuery(listSplineDescriptions=True) == []
    assert cmds.ls(type="hairPhysicalShader") == ["hairPhysicalShader1"]


def test_legacy_xgen_api(tmp_path=None):
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]
    cmds.select(plane)
    assert xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides") == \
        "description1"                                                                                # row 4050
    assert xg.createDescription("collection1", "bad", "Spline", "Random", "Renderman", "Groom") == ""
    assert xg.palettes() == ("collection1",) and xg.descriptions("collection1") == ("description1",)
    assert xg.objects("collection1", "description1") == ("RendermanRenderer", "SplinePrimitive",
                                                          "RandomGenerator", "GLRenderer")
    assert xg.getAttr("width", "collection1", "description1", "SplinePrimitive") == "$a=0.1;#0.005,0.5\\n$a"
    assert xg.setAttr("length", "2.5", "collection1", "description1", "SplinePrimitive")             # row 4054
    assert xg.getAttr("length", "collection1", "description1", "SplinePrimitive") == "2.5"
    assert [xg.addFXModule("collection1", "description1", t) for t in ("NoiseFXModule", "ClumpingFXModule")] == \
        ["Noise1", "Clumping1"]                                                                       # row 4055
    assert xg.fxModules("collection1", "description1") == ("Clumping1", "Noise1")
    assert cmds.nodeType("collection1") == "xgmPalette" and cmds.nodeType("description1Shape") == "xgmDescription"
    assert sorted(cmds.ls(type=["xgmPalette", "xgmDescription"])) == ["collection1", "description1Shape"]
    assert bpy.data.objects["description1"].parent.name == "collection1"
    path = bpy.app.tempdir + "groom_test.xgen"
    xg.exportPalette("collection1", path)                                                             # row 4057
    sections = [ln.split()[0] for ln in open(path).read().splitlines()
                if ln and not ln.startswith(("#", "\t", " "))]
    assert sections[:4] == ["FileVersion", "Palette", "Description", "RendermanRenderer"]
    assert sections[-2:] == ["Patches", "endPatches"]
    assert xg.deleteDescription("collection1", "description1")                                       # row 4058
    assert xg.descriptions("collection1") == () and bpy.data.objects.get("description1") is None


def test_generate_menu_operators():
    from importlib import import_module as im
    menu_map = im(kit.MODULE + ".ui.menu_map")
    assert menu_map.MAP["Generate/Create Interactive Groom Splines"] == "allset.xgen_create_groom_splines"
    assert menu_map.MAP["Generate/Convert Interactive Groom to Polygons..."] == "allset.xgen_groom_to_polygons"
    _new()
    plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
    cmds.select(plane)
    bpy.context.view_layer.objects.active = bpy.data.objects[plane]
    assert bpy.ops.allset.xgen_create_groom_splines('EXEC_DEFAULT', description_name="description1", density=0.1,
                                                    length=1.0, cv_count=4) == {'FINISHED'}
    assert cmds.xgmSplineQuery("description1_Shape", splineCount=True) == 10
    bpy.context.view_layer.objects.active = bpy.data.objects["description1"]
    assert bpy.ops.allset.xgen_groom_to_polygons('EXEC_DEFAULT', combine_mesh=True) == {'FINISHED'}
    assert cmds.polyEvaluate("polySurface1", vertex=True) == 80
