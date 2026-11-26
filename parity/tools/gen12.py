"""Generate batch-12 parity scenarios (1800+) into parity/scenarios/.

Untested Maya menu items (master/page/data.json) that a script can exercise: the runtime command (maya.mel) or the
command the menu item runs, with Maya's menu defaults. Runtime command strings were read in mayapy
(runTimeCommand -q -command); headless behaviour was probed first (scratch probes, not kept)."""
import os

OUT = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
NOPROC = "the runtime command calls a UI procedure that headless mayapy lacks (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, mel, extra)


def add(slug, desc, menu, body, mel=False, **extra):
    SPECS.append((slug, desc, menu, body, mel, extra))


# --- Hypershade > Create: utility / texture / material nodes (name, type, default inputs) --------------------------
MU = "Hypershade/Create/Math Utilities/"
ML = "Hypershade/Create/Math Linear Utilities/"
HS = [
    # (type, menu, flag, attrs)
    ("and", MU + "Comparison/And", "asUtility", ["input1", "input2"]),
    ("not", MU + "Comparison/Not", "asUtility", ["input"]),
    ("or", MU + "Comparison/Or", "asUtility", ["input1", "input2"]),
    ("axisAngleToQuat", MU + "Conversion/Axis Angle To Quat", "asUtility", ["inputAxis", "inputAngle"]),
    ("eulerToQuat", MU + "Conversion/Euler To Quat", "asUtility", ["inputRotate", "inputRotateOrder"]),
    ("quatToAxisAngle", MU + "Conversion/Quat To Axis Angle", "asUtility", ["inputQuatX", "inputQuatW"]),
    ("quatToEuler", MU + "Conversion/Quat To Euler", "asUtility", ["inputQuatW", "inputRotateOrder"]),
    ("timeToUnitConversion", MU + "Conversion/Time To Unit Conversion", "asUtility", ["input"]),
    ("unitToTimeConversion", MU + "Conversion/Unit To Time Conversion", "asUtility", ["input"]),
    ("angleBetween", MU + "Operation/Angle Between", "asUtility", ["vector1", "vector2"]),
    ("blendWeighted", MU + "Operation/Blend Weighted", "asUtility", []),
    ("negate", MU + "Operation/Negate", "asUtility", ["input"]),
    ("quatAdd", MU + "Operation/Quat Add", "asUtility", ["input1QuatW", "input2QuatW"]),
    ("quatConjugate", MU + "Operation/Quat Conjugate", "asUtility", ["inputQuatX", "inputQuatW"]),
    ("quatInvert", MU + "Operation/Quat Invert", "asUtility", ["inputQuatX", "inputQuatW"]),
    ("quatNegate", MU + "Operation/Quat Negate", "asUtility", ["inputQuatX", "inputQuatW"]),
    ("quatNormalize", MU + "Operation/Quat Normalize", "asUtility", ["inputQuatX", "inputQuatW"]),
    ("quatProd", MU + "Operation/Quat Prod", "asUtility", ["input1QuatW", "input2QuatW"]),
    ("quatSlerp", MU + "Operation/Quat Slerp", "asUtility", ["inputT", "angleInterpolation", "input1QuatW"]),
    ("quatSub", MU + "Operation/Quat Sub", "asUtility", ["input1QuatW", "input2QuatW"]),
    ("addMatrix", MU + "Transformation/Add Matrix", "asUtility", []),
    ("axisFromMatrix", MU + "Transformation/Axis From Matrix", "asUtility", ["input"]),
    ("columnFromMatrix", MU + "Transformation/Column From Matrix", "asUtility", ["input", "matrix"]),
    ("determinant", MU + "Transformation/Determinant", "asUtility", ["input"]),
    ("fourByFourMatrix", MU + "Transformation/Four By Four Matrix", "asUtility", ["in00", "in11", "in30"]),
    ("holdMatrix", MU + "Transformation/Hold Matrix", "asUtility", ["inMatrix"]),
    ("inverseMatrix", MU + "Transformation/Inverse Matrix", "asUtility", ["inputMatrix"]),
    ("multMatrix", MU + "Transformation/Mult Matrix", "asUtility", []),
    ("multiplyPointByMatrix", MU + "Transformation/Multiply Point By Matrix", "asUtility", ["input", "matrix"]),
    ("multiplyVectorByMatrix", MU + "Transformation/Multiply Vector By Matrix", "asUtility", ["input", "matrix"]),
    ("rotationFromMatrix", MU + "Transformation/Rotation From Matrix", "asUtility", ["input"]),
    ("rowFromMatrix", MU + "Transformation/Row From Matrix", "asUtility", ["input", "matrix"]),
    ("scaleFromMatrix", MU + "Transformation/Scale From Matrix", "asUtility", ["input"]),
    ("translationFromMatrix", MU + "Transformation/Translation From Matrix", "asUtility", ["input"]),
    ("transposeMatrix", MU + "Transformation/Transpose Matrix", "asUtility", ["inputMatrix"]),
    ("wtAddMatrix", MU + "Transformation/Weighted Add Matrix", "asUtility", []),
    ("choice", "Hypershade/Create/Scalar Utilities/Choice", "asUtility", ["selector"]),
    ("chooser", "Hypershade/Create/Scalar Utilities/Chooser", "asUtility", []),
    ("colorLogic", "Hypershade/Create/Scalar Utilities/Color Logic", "asUtility", ["colorA", "colorB", "operation"]),
    ("curveInfo", "Hypershade/Create/Scalar Utilities/Curve Info", "asUtility", []),
    ("floatCondition", "Hypershade/Create/Scalar Utilities/Float Condition", "asUtility", ["floatA", "floatB", "condition"]),
    ("floatMask", "Hypershade/Create/Scalar Utilities/Float Mask", "asUtility", ["inFloat", "mask"]),
    ("frameCache", "Hypershade/Create/Scalar Utilities/Frame Cache", "asUtility", ["varyTime", "stream"]),
    ("surfaceInfo", "Hypershade/Create/Scalar Utilities/Surface Info", "asUtility", []),
    ("colorCondition", "Hypershade/Create/Color Utilities/Color Condition", "asUtility", ["colorA", "alphaA", "colorB", "condition"]),
    ("colorMask", "Hypershade/Create/Color Utilities/Color Mask", "asUtility", ["inColor", "inAlpha", "mask"]),
    ("floatLogic", "Hypershade/Create/Color Utilities/Float Logic", "asUtility", ["floatA", "floatB", "operation"]),
    ("premultiply", "Hypershade/Create/Color Utilities/Premultiply", "asUtility", ["inColor", "inAlpha"]),
    ("unpremultiply", "Hypershade/Create/Color Utilities/Unpremultiply", "asUtility", ["inColor", "inAlpha"]),
    ("surfaceLuminance", "Hypershade/Create/Color Utilities/Surf. Luminance", "asUtility", ["normalCamera"]),
    ("bulge", "Hypershade/Create/2D Textures/Bulge", "asTexture", ["uWidth", "vWidth", "alphaGain"]),
    ("cloth", "Hypershade/Create/2D Textures/Cloth", "asTexture", ["uWidth", "vWidth", "alphaGain"]),
    ("mandelbrot", "Hypershade/Create/2D Textures/Mandelbrot", "asTexture", ["centerU", "centerV", "alphaGain"]),
    ("ocean", "Hypershade/Create/2D Textures/Ocean", "asTexture", ["time", "scale", "alphaGain"]),
    ("crater", "Hypershade/Create/3D Textures/Crater", "asTexture", ["alphaGain", "wrap"]),
    ("snow", "Hypershade/Create/3D Textures/Snow", "asTexture", ["alphaGain", "wrap"]),
    ("mandelbrot3D", "Hypershade/Create/3D Textures/Mandelbrot 3D", "asTexture", ["alphaGain", "wrap"]),
    ("envChrome", "Hypershade/Create/Environment Textures/Env Chrome", "asTexture", []),
    ("stencil", "Hypershade/Create/General Utilities/Stencil", "asUtility", ["mask", "edgeBlend"]),
    ("projection", "Hypershade/Create/General Utilities/Projection", "asUtility", ["alphaGain", "wrap"]),
    ("arrayMapper", "Hypershade/Create/General Utilities/Array Mapper", "asUtility", ["minValue", "maxValue"]),
    ("blendDevice", "Hypershade/Create/General Utilities/Blend Device", "asUtility", ["blender", "time"]),
    ("lightInfo", "Hypershade/Create/General Utilities/Light Info", "asUtility", ["lightDirectionOnly"]),
    ("angleBetweenDL", ML + "Operation/Angle Between Double Linear", "asUtility", ["vector1", "vector2"]),
    ("negateDL", ML + "Operation/Negate Double Linear", "asUtility", ["input"]),
    ("axisFromMatrixDL", ML + "Transformation/Axis From Matrix Double Linear", "asUtility", ["input"]),
    ("columnFromMatrixDL", ML + "Transformation/Column From Matrix Double Linear", "asUtility", ["input", "matrix"]),
    ("determinantDL", ML + "Transformation/Determinant Double Linear", "asUtility", ["input"]),
    ("distanceBetweenDL", ML + "Transformation/Distance Between Double Linear", "asUtility", ["point1", "point2"]),
    ("multiplyPointByMatrixDL", ML + "Transformation/Multiply Point By Matrix Double Linear", "asUtility", ["input", "matrix"]),
    ("multiplyVectorByMatrixDL", ML + "Transformation/Multiply Vector By Matrix Double Linear", "asUtility", ["input", "matrix"]),
    ("pointMatrixMultDL", ML + "Transformation/Point Matrix Multiply Double Linear", "asUtility", ["inPoint", "inMatrix"]),
    ("rowFromMatrixDL", ML + "Transformation/Row From Matrix Double Linear", "asUtility", ["input", "matrix"]),
    ("scaleFromMatrixDL", ML + "Transformation/Scale From Matrix Double Linear", "asUtility", ["input"]),
    ("translationFromMatrixDL", ML + "Transformation/Translation From Matrix Double Linear", "asUtility", ["input"]),
    ("oceanShader", "Hypershade/Create/Materials/Ocean Shader", "asShader", ["translucence", "translucenceDepth"]),
    ("particleCloud", "Hypershade/Create/Volumetric Materials/Particle Cloud", "asShader", ["density", "glowIntensity"]),
]
PLUG = {"and": "", "not": "", "or": ""}
for typ, menu, flag, attrs in HS:
    label = menu.split("/", 2)[2].replace("/", " > ")
    head = ""
    if typ in ("colorLogic", "floatCondition", "floatMask", "colorCondition", "colorMask", "floatLogic",
               "premultiply", "unpremultiply"):
        head = 'cmds.loadPlugin("lookdevKit", quiet=True)\n'
    elif typ.startswith("quat") or typ in ("axisAngleToQuat", "eulerToQuat"):
        head = 'cmds.loadPlugin("quatNodes", quiet=True)\n'
    body = head + 'n = cmds.shadingNode("%s", %s=True)\nout_name = n\nout_type = cmds.nodeType(n)\n' % (typ, flag)
    if attrs:
        body += "out_attrs = {a: cmds.getAttr(n + \".\" + a) for a in %r}\n" % (attrs,)
    add("hs_" + typ.lower(), "Hypershade > Create > %s (shadingNode -%s %s): node name, type and default values."
        % (label, flag, typ), [menu], body)

# --- Display > NURBS / Transform Display / Animation (toggle runtime commands) ------------------------------------------
SRF = 's = cmds.sphere(n="ball")[0]\nshp = cmds.listRelatives(s, shapes=True)[0]\ncmds.select(s)\n'
for rt, item, attrs in (("ToggleCVs", "CVs", ["dispCV"]), ("ToggleEditPoints", "Edit Points", ["dispEP"]),
                        ("ToggleHulls", "Hulls", ["dispHull"]), ("ToggleSurfaceOrigin", "Surface Origins", ["dispOrigin"])):
    add("dp_nurbs_" + item.lower().replace(" ", "_"), "Display > NURBS > %s (%s) on a selected NURBS sphere, twice." % (item, rt),
        ["Display/NURBS/" + item], SRF + 'mel.eval("%s")\nout_on = [cmds.getAttr(shp + "." + a) for a in %r]\n'
        'mel.eval("%s")\nout_off = [cmds.getAttr(shp + "." + a) for a in %r]\n' % (rt, attrs, rt, attrs), mel=True)
SM = ["simplifyMode", "simplifyU", "simplifyV", "divisionsU", "divisionsV", "curvePrecision", "curvePrecisionShaded"]
for rt, item in (("NURBSSmoothnessHull", "Hull"), ("NURBSSmoothnessRough", "Rough"), ("NURBSSmoothnessMedium", "Medium"),
                 ("NURBSSmoothnessFine", "Fine")):
    pre = 'mel.eval("NURBSSmoothnessFine")\n' if item != "Fine" else 'mel.eval("NURBSSmoothnessHull")\n'
    add("dp_nurbs_smoothness_" + item.lower(), "Display > NURBS > %s (%s: displaySmoothness, menu defaults) on a NURBS sphere." % (item, rt),
        ["Display/NURBS/" + item], SRF + pre + 'mel.eval("%s")\nout_d = {a: cmds.getAttr(shp + "." + a) for a in %r}\n' % (rt, SM), mel=True)
CUBE = 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\n'
for rt, item, attr in (("ToggleRotationPivots", "Rotate Pivots", "displayRotatePivot"),
                       ("ToggleScalePivots", "Scale Pivots", "displayScalePivot"),
                       ("ToggleSelectionHandles", "Selection Handles", "displayHandle")):
    add("dp_transform_" + item.lower().replace(" ", "_"), "Display > Transform Display > %s (%s: toggle) on a selected cube, twice." % (item, rt),
        ["Display/Transform Display/" + item], CUBE + 'mel.eval("%s")\nout_on = cmds.getAttr(b + ".%s")\nmel.eval("%s")\nout_off = cmds.getAttr(b + ".%s")\n'
        % (rt, attr, rt, attr), mel=True)
LAT = 'b = cmds.polyCube(n="box")[0]\nffd, lat, base = cmds.lattice(b, n="ffd")\nls = cmds.listRelatives(lat, shapes=True)[0]\ncmds.select(lat)\n'
for rt, item, attr in (("ToggleLatticePoints", "Lattice Points", "dispPoints"), ("ToggleLatticeShape", "Lattice Shape", "dispLattice")):
    add("dp_" + item.lower().replace(" ", "_"), "Display > Animation > %s (%s: toggle) on a selected lattice." % (item, rt),
        ["Display/Animation/" + item], LAT + 'mel.eval("%s")\nout_d = cmds.getAttr(ls + ".%s")\n' % (rt, attr), mel=True)

# --- Display > Polygons (setPolygonDisplaySettings: a UI procedure, no-op in headless mayapy) ---------------------------
PD = ["displayVertices", "displayBorders", "displayEdges", "displayCenter", "displayTriangles", "displayUVs",
      "displayMapBorders", "displayItemNumbers", "displayNonPlanar", "backfaceCulling", "vertexBackfaceCulling",
      "displayNormal", "normalType", "displayTangent", "displayInvisibleFaces", "borderWidth"]
PDQ = 'out_d = {a: cmds.getAttr(shp + "." + a) for a in %r}\n' % (PD,)
PCUBE = 'b = cmds.polyCube(n="box")[0]\nshp = cmds.listRelatives(b, shapes=True)[0]\ncmds.select(b)\n'
for rt, item in (("ToggleVertices", "Vertices"), ("ToggleBorderEdges", "Border Edges"), ("ToggleCreaseEdges", "Crease Edges"),
                 ("ToggleCreaseVertices", "Crease Vertices"), ("ToggleUVs", "UVs"), ("ToggleUnsharedUVs", "Unshared UVs"),
                 ("ToggleVertIDs", "Component IDs/Vertices"), ("ToggleEdgeIDs", "Component IDs/Edges"),
                 ("ToggleFaceIDs", "Component IDs/Faces"), ("ToggleTangentDisplay", "Tangents"),
                 ("ToggleBackfaceGeometry", "Backface Culling"), ("ToggleKeepWireCulling", "Culling Options/Keep Wire"),
                 ("ToggleKeepHardEdgeCulling", "Culling Options/Keep Hard Edges"),
                 ("ToggleCullingVertices", "Culling Options/Keep Vertices"), ("ToggleHoleFaces", "Invisible Faces")):
    add("dp_poly_" + item.lower().replace(" ", "_").replace("/", "_"),
        "Display > Polygons > %s (%s: setPolygonDisplaySettings) on a selected cube." % (item.replace("/", " > "), rt),
        ["Display/Polygons/" + item], PCUBE + 'mel.eval("%s")\n' % rt + PDQ, mel=True,
        unverified=NOPROC % "setPolygonDisplaySettings")
add("dp_poly_custom_display", "Display > Polygons > Custom Polygon Display (CustomPolygonDisplay: polysDisplaySetup 0, option-box defaults) on a selected cube.",
    ["Display/Polygons/Custom Polygon Display"], PCUBE + 'mel.eval("CustomPolygonDisplay")\n' + PDQ, mel=True)

# --- Mesh Display: Color Material Channel / Material Blend Setting (polyOptions) ---------------------------------------
for item, val in (("None", "none"), ("Ambient", "ambient"), ("Ambient+Diffuse", "ambientDiffuse"), ("Diffuse", "diffuse"),
                  ("Specular", "specular"), ("Emission", "emission")):
    add("md_color_channel_" + val.lower(), "Mesh Display > Color Material Channel > %s (polyOptions -colorMaterialChannel %s) on a selected cube." % (item, val),
        ["Mesh Display/Color Material Channel/" + item], PCUBE + 'cmds.polyOptions(colorMaterialChannel="%s")\nout_c = cmds.getAttr(shp + ".displayColorChannel")\nout_dc = cmds.getAttr(shp + ".displayColors")\n' % val)
for item, val in (("Overwrite", "overwrite"), ("Add", "add"), ("Subtract", "subtract"), ("Multiply", "multiply"),
                  ("Divide", "divide"), ("Average", "average"), ("Modulate 2x", "modulate2x")):
    pre = 'cmds.polyOptions(materialBlend="add")\n' if val == "overwrite" else ""
    add("md_material_blend_" + val.lower(), "Mesh Display > Material Blend Setting > %s (polyOptions -materialBlend %s) on a selected cube." % (item, val),
        ["Mesh Display/Material Blend Setting/" + item], PCUBE + pre + 'cmds.polyOptions(materialBlend="%s")\nout_mb = cmds.getAttr(shp + ".materialBlend")\n' % val)

# --- Display > Per Camera Visibility (perCameraVisibility, the command the menu's procedure runs) ---------------------
PCV = '''b = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cam = cmds.camera(n="cam")[0]
cam2 = cmds.camera(n="cam2")[0]
'''
PCVQ = ('out_ex = sorted(mel.eval("perCameraVisibility -c %s -q -ex" % cam) or [])\n'
        'out_hi = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam) or [])\n'
        'out_hi2 = sorted(mel.eval("perCameraVisibility -c %s -q -hi" % cam2) or [])\n')
add("dp_pcv_exclusive", "Display > Per Camera Visibility > Exclusive To Camera (perCameraVisibility -exclusive) of a cube to a camera.",
    ["Display/Per Camera Visibility/Exclusive To Camera"], PCV + 'cmds.perCameraVisibility(b, camera=cam, exclusive=True)\n' + PCVQ, mel=True)
add("dp_pcv_hidden", "Display > Per Camera Visibility > Hidden From Camera (perCameraVisibility -hide) of a cube and a sphere.",
    ["Display/Per Camera Visibility/Hidden From Camera"], PCV + 'cmds.perCameraVisibility(b, c, camera=cam, hide=True)\n' + PCVQ, mel=True)
add("dp_pcv_remove_exclusive", "Display > Per Camera Visibility > Remove From Exclusive (perCameraVisibility -exclusive -remove).",
    ["Display/Per Camera Visibility/Remove From Exclusive"], PCV + 'cmds.perCameraVisibility(b, c, camera=cam, exclusive=True)\ncmds.perCameraVisibility(b, camera=cam, exclusive=True, remove=True)\n' + PCVQ, mel=True)
add("dp_pcv_remove_hidden", "Display > Per Camera Visibility > Remove From Hidden (perCameraVisibility -hide -remove).",
    ["Display/Per Camera Visibility/Remove From Hidden"], PCV + 'cmds.perCameraVisibility(b, c, camera=cam, hide=True)\ncmds.perCameraVisibility(c, camera=cam, hide=True, remove=True)\n' + PCVQ, mel=True)
add("dp_pcv_remove_all_for_camera", "Display > Per Camera Visibility > Remove All For Camera (perCameraVisibility -removeCamera).",
    ["Display/Per Camera Visibility/Remove All For Camera"], PCV + 'cmds.perCameraVisibility(b, camera=cam, hide=True)\ncmds.perCameraVisibility(c, camera=cam2, hide=True)\ncmds.perCameraVisibility(camera=cam, removeCamera=True)\n' + PCVQ, mel=True)
add("dp_pcv_remove_all", "Display > Per Camera Visibility > Remove All (perCameraVisibility -removeAll).",
    ["Display/Per Camera Visibility/Remove All"], PCV + 'cmds.perCameraVisibility(b, camera=cam, hide=True)\ncmds.perCameraVisibility(c, camera=cam2, hide=True)\ncmds.perCameraVisibility(removeAll=True)\n' + PCVQ, mel=True)

# --- Edit > Delete (All) by Type / Select > All by Type -----------------------------------------------------------------
DELQ = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'
add("ed_delete_all_expressions", "Edit > Delete All by Type > Non-particle Expressions (DeleteAllExpressions: delete -all -expressions).",
    ["Edit/Delete All by Type/Non-particle Expressions"], '''b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
cmds.expression(s="box.translateY = frame * 0.5;", n="ex1")
cmds.expression(s="box2.translateX = frame;", n="ex2")
mel.eval("DeleteAllExpressions")
out_ex = cmds.ls(type="expression")
cmds.currentTime(10)
out_y = cmds.getAttr(b + ".translateY")
''', mel=True)
add("ed_delete_expressions", "Edit > Delete by Type > Non-particle Expressions (DeleteExpressions) of the selected cube only.",
    ["Edit/Delete by Type/Non-particle Expressions"], '''b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
cmds.expression(s="box.translateY = frame * 0.5;", n="ex1")
cmds.expression(s="box2.translateX = frame;", n="ex2")
cmds.select(b)
mel.eval("DeleteExpressions")
out_ex = cmds.ls(type="expression")
''', mel=True)
add("ed_delete_all_controllers", "Edit > Delete All by Type > Controllers (DeleteAllControllers) after tagging two cubes as controllers.",
    ["Edit/Delete All by Type/Controllers"], '''b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
cmds.controller(b)
cmds.controller(c)
out_before = len(cmds.ls(type="controller"))
mel.eval("DeleteAllControllers")
out_after = cmds.ls(type="controller")
''', mel=True)
RBC = '''a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(a, b)
mel.eval("CreatePinConstraint")
cmds.select(clear=True)
'''
add("ed_delete_all_rigid_constraints", "Edit > Delete All by Type > Rigid Constraints (DeleteAllRigidConstraints) after a pin constraint.",
    ["Edit/Delete All by Type/Rigid Constraints"], RBC + 'mel.eval("DeleteAllRigidConstraints")\nout_c = cmds.ls(type="rigidConstraint")\nout_rb = len(cmds.ls(type="rigidBody"))\n', mel=True)
add("se_all_rigid_constraints", "Select > All by Type > Rigid Constraints (SelectAllRigidConstraints) after a pin constraint.",
    ["Select/All by Type/Rigid Constraints"], RBC + 'mel.eval("SelectAllRigidConstraints")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
SC = '''b = cmds.polySphere(n="ball")[0]
sc = cmds.sculpt(b)
cmds.select(clear=True)
'''
add("ed_delete_all_sculpt_objects", "Edit > Delete All by Type > Sculpt Objects (DeleteAllSculptObjects) after a sculpt deformer on a sphere.",
    ["Edit/Delete All by Type/Sculpt Objects"], SC + 'mel.eval("DeleteAllSculptObjects")\nout_s = cmds.ls(type="sculpt")\n' + DELQ, mel=True)
add("se_all_sculpt_objects", "Select > All by Type > Sculpt Objects (SelectAllSculptObjects) after a sculpt deformer on a sphere.",
    ["Select/All by Type/Sculpt Objects"], SC + 'mel.eval("SelectAllSculptObjects")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
FL = 'fl = mel.eval("create3DFluid 5 5 5 5 5 5")\ncmds.select(clear=True)\n'
add("ed_delete_all_fluids", "Edit > Delete All by Type > Fluids (DeleteAllFluids) after a 3D fluid container.",
    ["Edit/Delete All by Type/Fluids"], FL + 'mel.eval("DeleteAllFluids")\nout_f = cmds.ls(type="fluidShape")\n' + DELQ, mel=True)
add("se_all_fluids", "Select > All by Type > Fluids (SelectAllFluids) after a 3D fluid container.",
    ["Select/All by Type/Fluids"], FL + 'mel.eval("SelectAllFluids")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
add("se_all_assets", "Select > All by Type > Assets (SelectAllAssets) after an asset container holding a sphere.",
    ["Select/All by Type/Assets"], 'b = cmds.polySphere(n="ball")[0]\ncmds.container(n="asset1", addNode=[b])\ncmds.select(clear=True)\nmel.eval("SelectAllAssets")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
add("se_all_follicles", "Select > All by Type > Follicles (SelectAllFollicles) with two follicles.",
    ["Select/All by Type/Follicles"], 'f1 = cmds.createNode("follicle")\nf2 = cmds.createNode("follicle")\ncmds.select(clear=True)\nmel.eval("SelectAllFollicles")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
add("se_all_brushes", "Select > All by Type > Brushes (SelectAllBrushes) with two Paint Effects brush nodes.",
    ["Select/All by Type/Brushes"], 'b1 = cmds.createNode("brush")\nb2 = cmds.createNode("brush")\ncmds.select(clear=True)\nmel.eval("SelectAllBrushes")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)

# --- Create ---------------------------------------------------------------------------------------------------------------
add("cr_partition", "Create > Sets > Partition (CreatePartition, defaults: an empty partition).",
    ["Create/Sets/Partition"], 'b = cmds.polyCube(n="box")[0]\ns1 = cmds.sets(b, n="set1")\ncmds.select(clear=True)\nmel.eval("CreatePartition")\nout_p = [p for p in cmds.ls(type="partition") if p not in ("characterPartition", "renderPartition")]\nout_sets = cmds.partition(out_p[0], q=True) or []\n', mel=True)
add("cr_construction_plane", "Create > Construction Plane (CreateConstructionPlane, defaults).",
    ["Create/Construction Plane"], 'cmds.select(clear=True)\nmel.eval("CreateConstructionPlane")\nout_p = cmds.ls(type="plane")\nout_sel = cmds.ls(sl=True)\nout_r = cmds.getAttr(cmds.listRelatives(out_p[0], parent=True)[0] + ".rotate")\n', mel=True)
for item, rt, shape in (("Sphere", "CreateVolumeSphere", "sphere"), ("Cube", "CreateVolumeCube", "box"), ("Cone", "CreateVolumeCone", "cone")):
    add("cr_volume_" + item.lower(), "Create > Volume Primitives > %s (%s: createImplicitVolume %s)." % (item, rt, item.lower()),
        ["Create/Volume Primitives/" + item], 'cmds.select(clear=True)\nmel.eval("%s")\nout_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\nout_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(shapes=True) if cmds.nodeType(n) != "camera"))\nout_mat = sorted(cmds.ls(materials=True))\nout_sel = cmds.ls(sl=True)\n' % rt, mel=True)
add("cr_volume_light", "Create > Lights > Volume Light (CreateVolumeLight, defaults).",
    ["Create/Lights/Volume Light", "Hypershade/Create/Lights/Volume Light"], 'cmds.select(clear=True)\nmel.eval("CreateVolumeLight")\nout_l = cmds.ls(type="volumeLight")\nout_i = cmds.getAttr(out_l[0] + ".intensity")\nout_sel = cmds.ls(sl=True)\n', mel=True)
add("hs_ambient_light", "Hypershade > Create > Lights > Ambient Light (shadingNode -asLight ambientLight).",
    ["Hypershade/Create/Lights/Ambient Light"], 'n = cmds.shadingNode("ambientLight", asLight=True)\nout_name = n\nout_shape = cmds.listRelatives(n, shapes=True)\nout_i = cmds.getAttr(out_shape[0] + ".intensity")\nout_amb = cmds.getAttr(out_shape[0] + ".ambientShade")\n')

# --- Deform / Mesh ---------------------------------------------------------------------------------------------------------
add("df_display_intermediate", "Deform > Display Intermediate Objects (DisplayIntermediateObjects) on a cube with a bend deformer.",
    ["Deform/Display Intermediate Objects"], 'b = cmds.polyCube(n="box")[0]\ncmds.nonLinear(b, type="bend")\ncmds.select(b)\nmel.eval("DisplayIntermediateObjects")\nout_io = {s: cmds.getAttr(s + ".intermediateObject") for s in sorted(cmds.listRelatives(b, shapes=True))}\nout_sel = cmds.ls(sl=True)\n', mel=True)
add("df_add_tweak", "Deform > Add Tweak (AddTweak: deformableShape -createTweakNode) on a selected cube.",
    ["Deform/Add Tweak"], 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("AddTweak")\nout_tw = cmds.ls(type="tweak")\ncmds.move(0, 1, 0, b + ".vtx[0]", r=True)\nout_pt = cmds.pointPosition(b + ".vtx[0]", world=True)\n', mel=True)
WR = '''p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
w = cmds.wire(p, wire=c1, n="wire1")[0]
cmds.select(c1)
'''
add("df_wire_parent_base", "Deform > Wire > Parent Base Wire (ParentBaseWire, defaults: group the wire and its base) of a selected wire curve.",
    ["Deform/Wire/Parent Base Wire"], WR + 'mel.eval("ParentBaseWire")\nout_par = [cmds.listRelatives(n, parent=True) for n in (c1, "c1BaseWire")]\nout_sel = cmds.ls(sl=True)\n', mel=True)
add("df_wire_show_base", "Deform > Wire > Show Base Wire (ShowBaseWire) of a selected wire curve.",
    ["Deform/Wire/Show Base Wire"], WR + 'mel.eval("ShowBaseWire")\nout_vis = cmds.getAttr("c1BaseWire.visibility")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True)
add("df_bake_topology_to_targets", "Deform > Blend Shape > Bake Topology To Targets (bakePartialHistory -prePostDeformers) after smoothing the base.",
    ["Deform/Blend Shape/Bake Topology To Targets"], '''base = cmds.polyCube(n="base")[0]
t1 = cmds.duplicate(base, n="t1")[0]
cmds.move(0, 0.5, 0, t1 + ".vtx[2:3]", r=True)
cmds.move(3, 0, 0, t1)
bs = cmds.blendShape(t1, base, n="bs")[0]
cmds.polySmooth(base)
cmds.select(base)
mel.eval("BakeTopologyToTargets")
out_n = [cmds.polyEvaluate(o, v=True) for o in (base, t1)]
''', mel=True)
add("me_assign_invisible_faces", "Edit Mesh > Assign Invisible Faces (PolyAssignSubdivHole: polyHole -assignHole 1) on one face of a cube.",
    ["Edit Mesh/Assign Invisible Faces"], 'b = cmds.polyCube(n="box")[0]\ncmds.select(b + ".f[1]")\nmel.eval("PolyAssignSubdivHole")\nout_h = cmds.ls(type="polyHoleFace")\n', mel=True)
PX = 'b = cmds.polyCube(n="box")[0]\ncmds.select(b)\nmel.eval("SmoothProxy")\nprox = [t for t in cmds.ls(transforms=True) if t.startswith("box") and t not in ("box", "boxSmoothProxyGroup")][0]\ncmds.select(prox)\n'
add("me_toggle_proxy_display", "Mesh > Smooth Proxy > Toggle Proxy Display (ToggleProxyDisplay: smoothingDisplayToggle 1) on a smooth proxy.",
    ["Mesh/Smooth Proxy/Toggle Proxy Display"], PX + 'mel.eval("ToggleProxyDisplay")\nout_vis = {s: cmds.getAttr(s + ".visibility") for s in sorted(cmds.ls(type="mesh"))}\n', mel=True)
add("me_both_proxy_subdiv", "Mesh > Smooth Proxy > Both Proxy and Subdiv Display (BothProxySubdivDisplay) after Toggle Proxy Display.",
    ["Mesh/Smooth Proxy/Both Proxy and Subdiv Display"], PX + 'mel.eval("ToggleProxyDisplay")\ncmds.select(prox)\nmel.eval("BothProxySubdivDisplay")\nout_vis = {s: cmds.getAttr(s + ".visibility") for s in sorted(cmds.ls(type="mesh"))}\n', mel=True)

# --- Key / Graph Editor time warp, Skeleton, Visualize, Constrain ---------------------------------------------------------
TW = '''c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
'''
add("ky_select_time_warp", "Key > Scene Time Warp > Select Scene Time Warp (SelectTimeWarp) after adding one.",
    ["Key/Scene Time Warp/Select Scene Time Warp", "Graph Editor/Edit/Scene Time Warp/Select Scene Time Warp"],
    TW + 'cmds.select(clear=True)\nmel.eval("SelectTimeWarp")\nout_sel = cmds.ls(sl=True)\n', mel=True)
add("ky_enable_time_warp", "Key > Scene Time Warp > Enable Scene Time Warp (EnableTimeWarp) toggled off after adding one.",
    ["Key/Scene Time Warp/Enable Scene Time Warp", "Graph Editor/Edit/Scene Time Warp/Enable Scene Time Warp"],
    TW + 'mel.eval("EnableTimeWarp")\nout_en = cmds.getAttr("time1.enableTimewarp")\n', mel=True)
add("ge_add_delete_time_warp", "Graph Editor > Edit > Scene Time Warp > Add / Delete Scene Time Warp (AddTimeWarp, DeleteTimeWarp).",
    ["Graph Editor/Edit/Scene Time Warp/Add Scene Time Warp", "Graph Editor/Edit/Scene Time Warp/Delete Scene Time Warp"],
    TW + 'out_added = cmds.getAttr("time1.enableTimewarp")\nmel.eval("DeleteTimeWarp")\nout_en = cmds.getAttr("time1.enableTimewarp")\n', mel=True)
add("sk_ik_handle_snap", "Skeleton > Enable IK Handle Snap (ToggleIKHandleSnap: ikSystem -snap) toggled off, then on again.",
    ["Skeleton/Enable IK Handle Snap"], 'mel.eval("ToggleIKHandleSnap")\nout_off = cmds.ikSystem(q=True, snap=True)\nmel.eval("ToggleIKHandleSnap")\nout_on = cmds.ikSystem(q=True, snap=True)\n', mel=True)
add("vi_animated_sweep", "Visualize > Create Animated Sweep (AnimationSweep: performAnimSweep, defaults) of a keyed curve.",
    ["Visualize/Create Animated Sweep"], '''c = cmds.curve(n="crv", d=1, p=[(0, 0, 0), (1, 0, 0)])
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=10, v=5)
cmds.select(c)
mel.eval("AnimationSweep")
out_srf = cmds.ls(type="nurbsSurface")
out_sel = cmds.ls(sl=True)
''', mel=True, dump=["nurbs"])
add("cn_modify_constrained_axis", "Constrain > Modify Constrained Axis (ModifyConstraintAxis, defaults: skip none) on a point constraint that skipped X.",
    ["Constrain/Modify Constrained Axis..."], 'a = cmds.polyCube(n="a")[0]\nb = cmds.polyCube(n="b")[0]\ncmds.move(3, 1, 2, b)\ncmds.pointConstraint(b, a, skip="x")\ncmds.select(a)\nmel.eval("ModifyConstraintAxis")\nout_t = cmds.getAttr(a + ".translate")\n', mel=True)

# --- Lighting/Shading > Assign Favorite / Existing Material, Hypershade Edit -----------------------------------------------
for item, typ in (("Blinn", "blinn"), ("Lambert", "lambert"), ("Phong", "phong"), ("Phong E", "phongE"),
                  ("Ramp Shader", "rampShader"), ("Surface Shader", "surfaceShader"), ("Use Background", "useBackground"),
                  ("Standard Surface", "standardSurface"), ("Layered Shader", "layeredShader"),
                  ("OpenPBR Surface", "openPBRSurface")):
    add("li_favorite_" + typ.lower(), "Lighting/Shading > Assign Favorite Material > %s (createAndAssignShader %s) on a selected cube." % (item, typ),
        ["Lighting/Shading/Assign Favorite Material/" + item], '''b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval('createAndAssignShader %s ""')
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_sg = sg
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
out_type = cmds.nodeType(out_mat[0])
''' % typ, mel=True, dump=["materials"])
add("li_existing_lambert1", "Lighting/Shading > Assign Existing Material > lambert1 (hyperShade -assign lambert1) on a cube that had a blinn.",
    ["Lighting/Shading/Assign Existing Material/Hypershade/lambert1"], '''b = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("blinn", asShader=True)
cmds.select(b)
cmds.hyperShade(assign=m)
cmds.select(b)
cmds.hyperShade(assign="lambert1")
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
''', dump=["materials"])
add("li_existing_standard_surface1", "Lighting/Shading > Assign Existing Material > standardSurface1 (hyperShade -assign standardSurface1) on a cube.",
    ["Lighting/Shading/Assign Existing Material/Hypershade/standardSurface1"], '''b = cmds.polyCube(n="box")[0]
cmds.select(b)
cmds.hyperShade(assign="standardSurface1")
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
''', dump=["materials"])
add("hs_delete_all_sg_materials", "Hypershade > Edit > Delete All by Type > Shading Groups and Materials (DeleteAllShadingGroupsAndMaterials) with two blinns.",
    ["Hypershade/Edit/Delete All by Type/Shading Groups and Materials"], '''b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
for o in (b, c):
    m = cmds.shadingNode("blinn", asShader=True)
    cmds.select(o)
    cmds.hyperShade(assign=m)
mel.eval("DeleteAllShadingGroupsAndMaterials")
out_m = sorted(cmds.ls(materials=True))
out_sg = sorted(cmds.ls(type="shadingEngine"))
''', mel=True)
LS = '''a = cmds.polyCube(n="boxA")[0]
l1 = cmds.pointLight(n="lamp1")
l2 = cmds.spotLight(n="lamp2")
cmds.lightlink(b=True, light=l1, object=a)
'''
add("li_select_lights_illuminating", "Lighting/Shading > Select Lights Illuminating Object (SelectLightsIlluminatingObject) with lamp1 unlinked from the cube.",
    ["Lighting/Shading/Select Lights Illuminating Object"], LS + 'cmds.select(a)\nmel.eval("SelectLightsIlluminatingObject")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True,
    unverified="RenLightingSelectLights errors in headless mayapy (lightlink query result type): record in GUI Maya (gui_record.py)")
add("li_select_lights_shadowing", "Lighting/Shading > Select Lights Shadowing Object (SelectLightsShadowingObject) with lamp2's shadow link broken.",
    ["Lighting/Shading/Select Lights Shadowing Object"], LS + 'cmds.lightlink(b=True, shadow=True, light=l2, object=a)\ncmds.select(a)\nmel.eval("SelectLightsShadowingObject")\nout_sel = sorted(cmds.ls(sl=True))\n', mel=True,
    unverified="RenShadowingSelectLights errors in headless mayapy (lightlink query result type): record in GUI Maya (gui_record.py)")

# --- Select > Convert Selection, UV Editor --------------------------------------------------------------------------------
add("se_convert_vertex_faces", "Select > Convert Selection > To Vertex Faces (ConvertSelectionToVertexFaces: PolySelectConvert 5) of a cube vertex.",
    ["Select/Convert Selection/To Vertex Faces"], 'a = cmds.polyCube(n="a")[0]\ncmds.select(a + ".vtx[0]", a + ".vtx[7]")\nmel.eval("ConvertSelectionToVertexFaces")\nout_sel = cmds.ls(sl=True, flatten=True)\n', mel=True)
add("uv_convert_contained_edges", "UV Editor > Select > Convert Selection > To Contained Edges (ConvertSelectionToContainedEdges: PolySelectConvert 20) of four cube vertices.",
    ["UV Editor/Select/Convert Selection/To Contained Edges"], 'a = cmds.polyCube(n="a")[0]\ncmds.select(a + ".vtx[0:3]")\nmel.eval("ConvertSelectionToContainedEdges")\nout_sel = cmds.ls(sl=True, flatten=True)\n', mel=True)
add("uv_convert_contained_faces", "UV Editor > Select > Convert Selection > To Contained Faces (ConvertSelectionToContainedFaces: PolySelectConvert 10) of six cube vertices.",
    ["UV Editor/Select/Convert Selection/To Contained Faces"], 'a = cmds.polyCube(n="a")[0]\ncmds.select(a + ".vtx[0:5]")\nmel.eval("ConvertSelectionToContainedFaces")\nout_sel = cmds.ls(sl=True, flatten=True)\n', mel=True)
UVS = 'a = cmds.polySphere(n="ball", sx=8, sy=6)[0]\ncmds.polyAutoProjection(a)\ncmds.select(a + ".map[*]")\n'
GCM = NOPROC % "getComponentMask needs the UV Editor"
for rt, item, q in (("SelectUVBackFacingComponents", "Select/Back-Facing", "sel"), ("SelectUVFrontFacingComponents", "Select/Front-Facing", "sel"),
                    ("SelectUVOverlappingComponents", "Select/Overlapping", "sel"), ("SelectUVNonOverlappingComponents", "Select/Non-Overlapping", "sel"),
                    ("UVOrientShells", "Modify/Orient Shells", "uv"), ("RandomizeShells", "Modify/Randomize Shells", "uv")):
    tail = 'out_sel = len(cmds.ls(sl=True, flatten=True))\n' if q == "sel" else 'out_uv = [cmds.polyEditUV(a + ".map[%d]" % i, q=True) for i in (0, 20, 40)]\n'
    add("uv_" + item.split("/")[1].lower().replace("-", "_").replace(" ", "_"), "UV Editor > %s (%s) on all UVs of an auto-projected sphere." % (item.replace("/", " > "), rt),
        ["UV Editor/" + item], UVS + 'mel.eval("%s")\n' % rt + tail, mel=True, unverified=GCM)

# --- Modify > Snap Align Objects (ordered component selection) ----------------------------------------------------------
SNP = '''cmds.selectPref(trackSelectionOrder=True)
a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(3, 1, 0, b)
cmds.rotate(0, 30, 20, b)
cmds.select(clear=True)
'''
SNQ = 'out_t = cmds.getAttr(a + ".translate")\nout_r = cmds.getAttr(a + ".rotate")\n'
for rt, item, comps in (("SnapPointToPoint", "Point to Point", ("a.vtx[0]", "b.vtx[7]")),
                        ("Snap2PointsTo2Points", "2 Points to 2 Points", ("a.vtx[0]", "a.vtx[1]", "b.vtx[6]", "b.vtx[7]")),
                        ("Snap3PointsTo3Points", "3 Points to 3 Points", ("a.vtx[0]", "a.vtx[1]", "a.vtx[2]", "b.vtx[6]", "b.vtx[7]", "b.vtx[4]"))):
    add("mo_snap_" + rt.lower(), "Modify > Snap Align Objects > %s (%s) with the points picked in order." % (item, rt),
        ["Modify/Snap Align Objects/" + item], SNP + "for p in %r:\n    cmds.select(p, add=True)\nmel.eval(\"%s\")\n" % (comps, rt) + SNQ, mel=True,
        unverified="the snap procedure finds no ordered points in headless mayapy: record in GUI Maya (gui_record.py)")


# headless mayapy can't record these (filled in after the first recording)
DROP = set()


def main():
    start = 1800
    for i, (slug, desc, menu, body, mel, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        for key in ("dump", "unverified", "limit"):
            if key in extra:
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\n' % (desc, parity)
        if mel:
            head += "import maya.mel as mel\n"
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__":
    main()
