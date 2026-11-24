"""maya.cmds look-alike: Maya material attributes, ls -materials and shading group connections
(command_line/cmds_material_ops.py), camera -q / -e and camera shape keys (cmds_camera_ops.py), NURBS primitives,
nurbsToPoly, textCurves, bakePartialHistory (cmds_nurbs_ops.py), ungroup -relative. Expected values are Maya
2027's (parity goldens 152-320)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-4):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) < tol


def test_new_scene_materials_and_shading_groups():
    _new()
    assert cmds.ls(materials=True) == ["lambert1", "standardSurface1", "openPBR_shader1", "particleCloud1"]
    assert cmds.listConnections("initialShadingGroup.surfaceShader") == ["openPBR_shader1"]
    assert cmds.listConnections("lambert1", t="shadingEngine") is None
    cube = cmds.polyCube()[0]
    shape = cmds.listRelatives(cube, shapes=True)[0]
    assert cmds.listConnections(shape, type="shadingEngine") == ["initialShadingGroup"]
    assert shape in cmds.sets("initialShadingGroup", q=True)


def test_material_attributes_in_maya_order():
    _new()
    blinn = cmds.shadingNode("blinn", asShader=True)
    assert blinn == "blinn1" and cmds.ls(sl=True) == ["blinn1"]
    keyable = cmds.listAttr(blinn, keyable=True)
    assert keyable[:4] == ["diffuse", "colorR", "colorG", "colorB"]
    assert keyable[-6:] == ["specularColorB", "reflectedColorR", "reflectedColorG", "reflectedColorB",
                            "eccentricity", "specularRollOff"]
    assert _close(cmds.getAttr(blinn + ".diffuse"), 0.8) and _close(cmds.getAttr(blinn + ".colorG"), 0.5)
    assert _close(cmds.getAttr(blinn + ".eccentricity"), 0.3)
    try:
        cmds.getAttr(blinn + ".lightDataArray.lightAmbient")
    except RuntimeError:
        pass
    else:
        raise AssertionError("lightDataArray is readable")
    cmds.setAttr(blinn + ".colorR", 1.0)
    assert _close(cmds.getAttr(blinn + ".color")[0], (1.0, 0.5, 0.5))
    cmds.setAttr(blinn + ".translucence", 0.25)            # kept on the material (no Blender input)
    assert _close(cmds.getAttr(blinn + ".translucence"), 0.25)
    cmds.setAttr(blinn + ".transparency", 0.5, 0.5, 0.5, type="double3")
    mat = bpy.data.materials[blinn]
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    assert _close(bsdf.inputs["Alpha"].default_value, 0.5)


def test_surface_shaders_map_to_principled():
    _new()
    ss = cmds.shadingNode("standardSurface", asShader=True)
    assert ss == "standardSurface2"
    assert _close(cmds.getAttr(ss + ".base"), 1.0) and _close(cmds.getAttr(ss + ".specular"), 1.0)
    assert _close(cmds.getAttr(ss + ".baseColor")[0], (0.8, 0.8, 0.8))
    cmds.setAttr(ss + ".base", 0.5)
    bsdf = next(n for n in bpy.data.materials[ss].node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    assert _close(bsdf.inputs["Base Color"].default_value[:3], (0.4, 0.4, 0.4))
    assert _close(cmds.getAttr(ss + ".baseColor")[0], (0.8, 0.8, 0.8))
    pbr = cmds.shadingNode("openPBRSurface", asShader=True)
    assert pbr == "openPBRSurface1"
    assert _close(cmds.getAttr(pbr + ".subsurfaceRadiusScale")[0], (1.0, 0.5, 0.25))
    assert _close(cmds.getAttr(pbr + ".coatIOR"), 1.6) and _close(cmds.getAttr(pbr + ".thinFilmIOR"), 1.4)
    ramp = cmds.shadingNode("rampShader", asShader=True)
    assert _close(cmds.getAttr(ramp + ".color[0].color_Color")[0], (0.5, 0.5, 0.5))
    assert cmds.getAttr(ramp + ".colorInput") == 0
    cmds.setAttr(ramp + ".color[0].color_Color", 1, 0, 0, type="double3")
    assert _close(cmds.getAttr(ramp + ".color[0].color_Color")[0], (1.0, 0.0, 0.0))
    layered = cmds.shadingNode("layeredShader", asShader=True)
    assert cmds.getAttr(layered + ".renderPassMode") == 1


def test_camera_query_edit_and_shape_keys():
    _new()
    cam, shape = cmds.camera(focalLength=50, horizontalFilmAperture=1.417, nearClipPlane=1)
    assert _close(cmds.camera(shape, q=True, focalLength=True), 50.0)
    assert _close(cmds.camera(cam, q=True, hfa=True), 1.417)
    assert _close(cmds.camera(cam, q=True, ncp=True), 1.0)
    cmds.camera(cam, e=True, fl=85)
    assert _close(cmds.getAttr(shape + ".focalLength"), 85.0)
    assert cmds.setKeyframe(shape, at="focalLength", t=1, v=35) == 1
    cmds.setKeyframe(shape, at="focalLength", t=24, v=85)
    cmds.currentTime(24)
    assert _close(cmds.getAttr(shape + ".focalLength"), 85.0)
    cmds.currentTime(1)
    assert _close(cmds.getAttr(shape + ".focalLength"), 35.0)


def test_nurbs_to_poly_control_points():
    _new()
    sph = cmds.sphere()[0]
    poly = cmds.nurbsToPoly(sph, format=3, polygonType=1)
    assert poly == ["nurbsToPoly1"]
    assert cmds.polyEvaluate(poly[0], vertex=True, face=True) == {"vertex": 56, "face": 48}
    assert cmds.objExists(sph)


def test_text_curves_and_partial_history_and_ungroup_relative():
    _new()
    top, node = cmds.textCurves(t="Hi")
    assert top == "Text_Hi_1" and node == "makeTextCurves1"
    assert cmds.listRelatives(top, children=True) == ["Char_H_1", "Char_i_1"]
    assert len(cmds.listRelatives(top, allDescendents=True, type="nurbsCurve") or []) == 3
    cube = cmds.polyCube()[0]
    cmds.polySmooth(cube, dv=1)
    cmds.bakePartialHistory(cube, prePostDeformers=True)
    assert cmds.polyEvaluate(cube, face=True) == 24
    a = cmds.polyCube()[0]
    cmds.move(1, 0, 0, a)
    grp = cmds.group(a, n="grp")
    cmds.move(0, 3, 0, grp)
    cmds.ungroup(grp, relative=True)
    assert _close(cmds.getAttr(a + ".translate")[0], (1.0, 0.0, 0.0))
