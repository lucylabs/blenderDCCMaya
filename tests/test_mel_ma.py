"""Maya ASCII (.ma) in the kit (kit/src/allset/mel: ma_file, ma_build, ma_writer): reading Maya's node form
(baked mesh data, construction history replayed, cameras, animCurves, per-face shading, sets, layers), writing
it back (Maya opens the kit's files: parity 3500+), cmds.file with .ma / .mb, File > Import / Export of .ma."""

import os
import tempfile
from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'
runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
ma_io = import_module(kit.MODULE + ".mel.ma_io")
ma_file = import_module(kit.MODULE + ".mel.ma_file")

SCENE = r'''//Maya ASCII 2027ff03 scene
requires maya "2027ff03";
currentUnit -l centimeter -a degree -t film;
fileInfo "application" "maya";
createNode transform -s -n "persp";
	setAttr ".v" no;
createNode transform -n "grp";
	setAttr ".t" -type "double3" 0 1 0 ;
createNode transform -n "flat" -p "grp";
	setAttr ".t" -type "double3" 2 0 0 ;
	setAttr ".r" -type "double3" 0 90 0 ;
createNode mesh -n "flatShape" -p "flat";
	setAttr ".iog[0].og[0].gcl" -type "componentList" 1 "f[0]";
	setAttr ".uvst[0].uvsn" -type "string" "map1";
	setAttr -s 6 ".uvst[0].uvsp[0:5]" -type "float2" 0 0 0.5 0 1 0 0 1 0.5 1 1 1;
	setAttr ".cuvs" -type "string" "map1";
	setAttr ".pt[4]" -type "float3"  0 0.5 0;
	setAttr -s 6 ".vt[0:5]"  -0.5 0 0.5 0 0 0.5 0.5 0 0.5 -0.5 0 -0.5 0 0 -0.5 0.5 0 -0.5;
	setAttr -s 7 ".ed[0:6]"  0 1 0 1 2 0 0 3 0 1 4 1 2 5 0 3 4 0 4 5 0;
	setAttr -s 2 -ch 8 ".fc[0:1]" -type "polyFaces"
		f 4 0 3 -6 -3
		mu 0 4 0 1 4 3
		f 4 1 4 -7 -4
		mu 0 4 1 2 5 4;
createNode transform -n "box";
	setAttr ".t" -type "double3" -3 0 0 ;
	addAttr -ci true -k true -sn "power" -ln "power" -dv 2 -at "double";
	setAttr -k on ".power" 7.5;
createNode mesh -n "boxShape" -p "box";
	setAttr ".uvst[0].uvsn" -type "string" "map1";
createNode transform -n "shotCam";
	setAttr ".t" -type "double3" 0 5 20 ;
createNode camera -n "shotCamShape" -p "shotCam";
	setAttr ".fl" 50;
createNode polyCube -n "polyCube1";
	setAttr ".w" 2;
	setAttr ".sd" 2;
createNode polyExtrudeFace -n "polyExtrudeFace1";
	setAttr ".ics" -type "componentList" 1 "f[2]";
	setAttr ".ltz" 1;
createNode animCurveTL -n "box_translateY";
	setAttr ".tan" 2;
	setAttr ".wgt" no;
	setAttr -s 2 ".ktv[0:1]"  1 0 10 4;
createNode lambert -n "redMat";
	setAttr ".c" -type "float3" 1 0 0 ;
createNode shadingEngine -n "redSG";
	setAttr ".ihi" 0;
	setAttr ".ro" yes;
createNode objectSet -n "pickSet";
createNode displayLayer -n "layerA";
	setAttr ".v" no;
	setAttr ".do" 1;
connectAttr "polyCube1.out" "polyExtrudeFace1.ip";
connectAttr "polyExtrudeFace1.out" "boxShape.i";
connectAttr "box_translateY.o" "box.ty";
connectAttr "redMat.oc" "redSG.ss";
connectAttr "flatShape.iog.og[0]" "redSG.dsm" -na;
connectAttr "box.iog" "pickSet.dsm" -na;
connectAttr "layerA.di" "shotCam.do";
// End of test.ma
'''


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _ma(text=SCENE):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "scene.ma")
    with open(p, "w") as fh:
        fh.write(text)
    return p


def _r(v, n=4):
    if isinstance(v, (list, tuple)):
        if len(v) == 1 and isinstance(v[0], (list, tuple)):
            v = v[0]
        return [round(x, n) + 0.0 for x in v]
    return round(v, n) + 0.0


def test_parse_typed_data():
    sc = ma_file.parse(SCENE)
    shape = sc.node("flatShape")
    assert shape.parent.name == "flat" and sc.node("|grp|flat") is shape.parent
    faces = [f for sa in shape.chunks("fc") for f in ma_file.poly_faces(sa.values)]
    assert faces[0]["edges"] == [0, 3, -6, -3] and faces[1]["uv"][0] == [1, 2, 5, 4]
    assert shape.multi("pt") == {4: ["0", "0.5", "0"]}
    assert sc.units == {"linear": "centimeter", "angle": "degree", "time": "film"}
    assert sc.incoming("boxShape") == [("polyExtrudeFace1.out", "boxShape.i")]


def test_open_ma_builds_the_scene():
    _new()
    b = ma_io.open_ma(_ma())
    assert not [m for m in b.skipped if "flat" in m or "box" in m], b.skipped
    # baked mesh: points with the .pt tweak, in the group's space
    assert cmds.listRelatives("flat", parent=True) == ["grp"]
    assert cmds.polyEvaluate("flat", v=True) == 6 and cmds.polyEvaluate("flat", f=True) == 2
    assert _r(cmds.pointPosition("flat.vtx[4]", local=True)) == [0, 0.5, -0.5]
    assert _r(cmds.xform("flat", q=True, ws=True, t=True)) == [2, 1, 0]
    assert bpy.data.objects["flat"].data.name == "flatShape"
    # history replayed: polyCube -w 2 -sd 2 then an extruded face
    assert cmds.polyEvaluate("box", f=True) == 14, cmds.polyEvaluate("box", f=True)
    hist = cmds.listHistory("box") or []
    assert "polyCube1" in hist and any(h.startswith("polyExtrudeFace") for h in hist), hist
    assert _r(cmds.getAttr("box.power")) == 7.5
    assert _r(cmds.keyframe("box.translateY", q=True, vc=True)) == [0, 4]
    assert _r(cmds.getAttr("shotCamShape.focalLength")) == 50
    assert cmds.sets("pickSet", q=True) == ["box"]
    assert set(cmds.sets("redSG", q=True) or []) == {"flat.f[0]"}, cmds.sets("redSG", q=True)
    assert "shotCam" in (cmds.editDisplayLayerMembers("layerA", q=True) or [])
    assert cmds.getAttr("layerA.visibility") in (0, False)


def test_export_and_read_back():
    _new()
    cube = cmds.polyCube(w=2, n="exCube")[0]
    cmds.move(1, 2, 3, cube)
    cmds.rotate(0, 30, 0, cube)
    cmds.setKeyframe(cube, at="translateX", t=1, v=1)
    cmds.setKeyframe(cube, at="translateX", t=12, v=5)
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0))
    cmds.joint(p=(0, 2, 0))
    cmds.select(clear=True)
    mat = cmds.shadingNode("blinn", asShader=True, n="blueMat")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="blueSG")
    cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(cube + ".f[0:1]", e=True, forceElement=sg)
    path = os.path.join(tempfile.mkdtemp(), "out.ma")
    w = ma_io.export_ma(path)
    text = open(path).read()
    assert text.startswith("//Maya ASCII") and 'createNode transform -n "exCube";' in text
    assert 'createNode joint -n "joint2" -p "joint1";' in text
    assert '-type "polyFaces"' in text and 'connectAttr "exCube_translateX.o" "exCube.tx";' in text
    assert 'connectAttr "exCubeShape.iog.og[0]" "blueSG.dsm" -na;' in text, w.skipped
    _new()
    ma_io.open_ma(path)
    assert _r(cmds.xform("exCube", q=True, ws=True, t=True)) == [1, 2, 3]
    assert _r(cmds.getAttr("exCube.rotateY")) == 30
    assert cmds.polyEvaluate("exCube", v=True) == 8
    assert _r(cmds.keyframe("exCube.translateX", q=True, vc=True)) == [1, 5]
    assert cmds.ls(type="joint") == [j1, "joint2"]
    assert set(cmds.sets("blueSG", q=True) or []) == {"exCube.f[0:1]"}, cmds.sets("blueSG", q=True)


def test_file_command_and_operators():
    _new()
    d = tempfile.mkdtemp()
    cmds.polySphere(n="ball")
    target = os.path.join(d, "saved.ma")
    cmds.file(rename=target)
    cmds.file(save=True, type="mayaAscii")
    assert os.path.isfile(target) and os.path.isfile(target[:-3] + ".blend")
    assert 'createNode transform -n "ball";' in open(target).read()
    exp = os.path.join(d, "exported.ma")
    cmds.file(exp, exportAll=True, type="mayaAscii", force=True)
    assert os.path.isfile(exp)
    _new()
    cmds.file(exp, i=True, type="mayaAscii")              # no exported.blend twin made by -exportAll? both exist
    assert cmds.objExists("ball")
    mb = os.path.join(d, "binary.mb")
    with open(mb, "wb") as fh:
        fh.write(b"FOR4")
    try:
        cmds.file(mb, open=True, force=True)
    except RuntimeError as ex:
        assert "closed format" in str(ex)
    else:
        raise AssertionError("a .mb must not open")
    _new()
    assert bpy.ops.allset.file_import('EXEC_DEFAULT', filepath=_ma(), import_type='AUTO') == {'FINISHED'}
    assert cmds.objExists("flat") and cmds.objExists("shotCam")
    out = os.path.join(d, "menu_export.ma")
    assert bpy.ops.allset.file_export_all('EXEC_DEFAULT', filepath=out, export_type='MA') == {'FINISHED'}
    assert 'createNode camera -n "shotCamShape" -p "shotCam";' in open(out).read()
    _new()
    assert bpy.ops.allset.open_maya_ascii(filepath=out) == {'FINISHED'}
    assert cmds.objExists("shotCam") and cmds.objExists("box")
