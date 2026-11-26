#!/usr/bin/env python3
"""Build the master Maya-parity list: every Maya menu item, editor menu item and hotkey with the kit's status,
the known gaps from the kit's issue study, and the parity harness results (parity/report.md).

Re-run after each harness run:  python3 master/build_master.py
Writes master/page/data.json (the page fetches it) and master/master_list.csv.
"""

import ast
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJ = ROOT.parent
GAP_RES = {"open", "partially-fixed", "wontfix-blender-limit", "wontfix-other", "unclear"}

# parity scenario -> Maya menu paths it exercises
SCENARIO_PATHS = {
    "01_poly_cube": ["Create/Polygon Primitives/Cube"],
    "02_poly_sphere": ["Create/Polygon Primitives/Sphere"],
    "03_poly_cylinder": ["Create/Polygon Primitives/Cylinder"],
    "04_poly_plane": ["Create/Polygon Primitives/Plane"],
    "05_poly_cone": ["Create/Polygon Primitives/Cone"],
    "06_poly_torus": ["Create/Polygon Primitives/Torus"],
    "07_transforms": [],
    "08_parenting": ["Edit/Group", "Edit/Parent"],
    "09_duplicate": ["Edit/Duplicate"],
    "10_freeze_reset_pivot": ["Modify/Freeze Transformations", "Modify/Reset Transformations", "Modify/Center Pivot"],
    "11_bevel_default": ["Edit Mesh/Bevel"],
    "12_bevel_scaled": ["Edit Mesh/Bevel"],
    "13_bevel_corner": ["Edit Mesh/Bevel"],
    "14_extrude_face": ["Edit Mesh/Extrude"],
    "15_smooth": ["Mesh/Smooth"],
    "16_unite": ["Mesh/Combine"],
    "17a_auto_projection_6": ["UV/Automatic"],
    "17b_auto_projection_3": ["UV/Automatic"],
    "18_planar_projection_y": ["UV/Planar"],
    "19_keyframes": ["Key/Set Key"],
    "20a_joint_chain": ["Skeleton/Create Joints"],
    "20b_joint_orient": ["Skeleton/Orient Joint"],
    "21a_locator": ["Create/Locator"],
    "21b_camera": ["Create/Cameras/Camera"],
}


# maya.cmds command -> Maya menu paths it implements (used to link every scenario to menu items)
CMD_PATHS = {
    "polyCube": ["Create/Polygon Primitives/Cube"], "polySphere": ["Create/Polygon Primitives/Sphere"],
    "polyCylinder": ["Create/Polygon Primitives/Cylinder"], "polyPlane": ["Create/Polygon Primitives/Plane"],
    "polyCone": ["Create/Polygon Primitives/Cone"], "polyTorus": ["Create/Polygon Primitives/Torus"],
    "polyPrism": ["Create/Polygon Primitives/Prism"], "polyPyramid": ["Create/Polygon Primitives/Pyramid"],
    "polyPipe": ["Create/Polygon Primitives/Pipe"], "polyHelix": ["Create/Polygon Primitives/Helix"],
    "polyPlatonic": ["Create/Polygon Primitives/Platonic Solid"],
    "sphere": ["Create/NURBS Primitives/Sphere"], "nurbsCube": ["Create/NURBS Primitives/Cube"],
    "cylinder": ["Create/NURBS Primitives/Cylinder"], "cone": ["Create/NURBS Primitives/Cone"],
    "nurbsPlane": ["Create/NURBS Primitives/Plane"], "torus": ["Create/NURBS Primitives/Torus"],
    "circle": ["Create/NURBS Primitives/Circle"], "nurbsSquare": ["Create/NURBS Primitives/Square"],
    "spaceLocator": ["Create/Locator"], "camera": ["Create/Cameras/Camera"], "textCurves": ["Create/Type"],
    "pointLight": ["Create/Lights/Point Light"], "spotLight": ["Create/Lights/Spot Light"],
    "directionalLight": ["Create/Lights/Directional Light"], "ambientLight": ["Create/Lights/Ambient Light"],
    "group": ["Edit/Group"], "ungroup": ["Edit/Ungroup"], "parent": ["Edit/Parent"], "duplicate": ["Edit/Duplicate"],
    "instance": ["Edit/Duplicate Special"], "delete": ["Edit/Delete"],
    "makeIdentity": ["Modify/Freeze Transformations", "Modify/Reset Transformations"],
    "matchTransform": ["Modify/Match Transformations/Match All Transforms"], "align": ["Modify/Snap Align Objects/Align Objects"],
    "polyBevel": ["Edit Mesh/Bevel"], "polyBevel3": ["Edit Mesh/Bevel"], "polyExtrudeFacet": ["Edit Mesh/Extrude"],
    "polyExtrudeEdge": ["Edit Mesh/Extrude"], "polyExtrudeVertex": ["Edit Mesh/Extrude"],
    "polyBridgeEdge": ["Edit Mesh/Bridge"], "polyCircularize": ["Edit Mesh/Circularize"],
    "polyCollapseEdge": ["Edit Mesh/Collapse"], "polyCollapseFacet": ["Edit Mesh/Collapse"],
    "polyConnectComponents": ["Edit Mesh/Connect"], "polyDelEdge": ["Edit Mesh/Delete Edge/Vertex"],
    "polyDelVertex": ["Edit Mesh/Delete Edge/Vertex"], "polyChipOff": ["Edit Mesh/Chip Off"],
    "polyDuplicateEdge": ["Edit Mesh/Duplicate Edge Loop"], "polyMergeVertex": ["Edit Mesh/Merge"],
    "polyPoke": ["Edit Mesh/Poke"], "polyWedgeFace": ["Edit Mesh/Wedge"], "polySubdivideFacet": ["Edit Mesh/Add Divisions"],
    "polySpinEdge": ["Edit Mesh/Spin Edge Forward"], "polySlideEdge": ["Edit Mesh/Slide Edge"],
    "polyFlipEdge": ["Edit Mesh/Flip Triangle Edge"], "polySplitRing": ["Mesh Tools/Insert Edge Loop"],
    "polySmooth": ["Mesh/Smooth"], "polyUnite": ["Mesh/Combine"], "polySeparate": ["Mesh/Separate"],
    "polyCBoolOp": ["Mesh/Booleans/Union", "Mesh/Booleans/Difference (A - B)", "Mesh/Booleans/Intersection"],
    "polyMirrorFace": ["Mesh/Mirror"], "polyReduce": ["Mesh/Reduce"], "polyTriangulate": ["Mesh/Triangulate"],
    "polyQuad": ["Mesh/Quadrangulate"], "polyCloseBorder": ["Mesh/Fill Hole"], "polyClean": ["Mesh/Cleanup..."],
    "polyRemesh": ["Mesh/Remesh"], "polyRetopo": ["Mesh/Retopologize"], "transferAttributes": ["Mesh/Transfer Attributes"],
    "polySoftEdge": ["Mesh Display/Soften Edge", "Mesh Display/Harden Edge"], "polyNormal": ["Mesh Display/Reverse"],
    "polyAutoProjection": ["UV/Automatic"], "polyPlanarProjection": ["UV/Planar"],
    "polyCylindricalProjection": ["UV/Cylindrical"], "polySphericalProjection": ["UV/Spherical"],
    "polyLayoutUV": ["UV/Layout"], "u3dLayout": ["UV/Layout"], "u3dUnfold": ["UV/Unfold"], "polyNormalizeUV": ["UV/Normalize"],
    "polyMapCut": ["UV/Cut"], "polyMapSewMove": ["UV/Sew"],
    "setKeyframe": ["Key/Set Key"], "cutKey": ["Edit/Keys/Cut Keys"], "copyKey": ["Edit/Keys/Copy Keys"],
    "pasteKey": ["Edit/Keys/Paste Keys"], "bakeResults": ["Key/Bake Simulation"], "setDrivenKeyframe": ["Key/Set Driven Key/Set..."],
    "joint": ["Skeleton/Create Joints"], "mirrorJoint": ["Skeleton/Mirror Joints"], "ikHandle": ["Skeleton/Create IK Handle"],
    "skinCluster": ["Skin/Bind Skin"], "copySkinWeights": ["Skin/Copy Skin Weights"],
    "parentConstraint": ["Constrain/Parent"], "pointConstraint": ["Constrain/Point"], "orientConstraint": ["Constrain/Orient"],
    "scaleConstraint": ["Constrain/Scale"], "aimConstraint": ["Constrain/Aim"], "poleVectorConstraint": ["Constrain/Pole Vector"],
    "geometryConstraint": ["Constrain/Geometry"], "normalConstraint": ["Constrain/Normal"], "tangentConstraint": ["Constrain/Tangent"],
    "blendShape": ["Deform/Blend Shape"], "cluster": ["Deform/Cluster"], "lattice": ["Deform/Lattice"],
    "deltaMush": ["Deform/Delta Mush"], "tension": ["Deform/Tension"], "softMod": ["Deform/Soft Modification"],
    "proximityWrap": ["Deform/Proximity Wrap"], "wire": ["Deform/Wire"],
    "loft": ["Surfaces/Loft"], "revolve": ["Surfaces/Revolve"], "planarSrf": ["Surfaces/Planar"], "extrude": ["Surfaces/Extrude"],
    "rebuildCurve": ["Curves/Rebuild"], "reverseCurve": ["Curves/Reverse Direction"], "offsetCurve": ["Curves/Offset/Offset Curve"],
    "attachCurve": ["Curves/Attach"], "detachCurve": ["Curves/Detach"], "smoothCurve": ["Curves/Smooth"],
    "nurbsToPoly": ["Modify/Convert/NURBS to Polygons"], "createDisplayLayer": ["Display/Create Display Layer"],
    # batch 8: commands existing scenarios already call, and the batch-8 ones
    "closeCurve": ["Curves/Open/Close"], "filletCurve": ["Curves/Fillet"], "extendCurve": ["Curves/Extend/Extend Curve"],
    "insertKnotCurve": ["Curves/Insert Knot"], "boundary": ["Surfaces/Boundary"], "squareSurface": ["Surfaces/Square"],
    "singleProfileBirailSurface": ["Surfaces/Birail/Birail 1 Tool"], "doubleProfileBirailSurface": ["Surfaces/Birail/Birail 2 Tool"],
    "insertKnotSurface": ["Surfaces/Insert Isoparms"], "rebuildSurface": ["Surfaces/Rebuild"],
    "reverseSurface": ["Surfaces/Reverse Direction"], "bezierCurveToNurbs": ["Modify/Convert/Bezier Curve to NURBS"],
    "polyEditEdgeFlow": ["Edit Mesh/Edit Edge Flow"], "polyAppend": ["Mesh Tools/Append to Polygon"],
    "polySplit": ["Mesh Tools/Multi-Cut"], "polyCrease": ["Mesh Tools/Crease Tool"], "sculpt": ["Deform/Sculpt"],
    "pathAnimation": ["Constrain/Motion Paths/Attach to Motion Path"], "character": ["Key/Create Character Set"],
    "scaleKey": ["Key/Scale Keys", "Edit/Keys/Scale Keys"], "snapKey": ["Key/Snap Keys", "Edit/Keys/Snap Keys"],
    "hide": ["Display/Hide/Hide Selection"], "addAttr": ["Modify/Add Attribute..."], "deleteAttr": ["Modify/Delete Attribute..."],
    "polyAverageVertex": ["Edit Mesh/Average Vertices"], "polyUnsmooth": ["Mesh/Unsmooth"],
    "polyAverageNormal": ["Mesh Display/Average"], "polySetToFaceNormal": ["Mesh Display/Set to Face"],
    "polyColorPerVertex": ["Mesh Display/Apply Color"], "polyMapDel": ["UV/Delete UVs"], "polyMergeUV": ["UV/Merge UVs"],
    "polyMapSew": ["UV/Sew UV Edges"], "u3dAutoSeam": ["UV/Auto Seams"], "polyContourProjection": ["UV/Contour Stretch"],
    "polyToCurve": ["Modify/Convert/Polygon Edges to Curve"], "nurbsCurveToBezier": ["Modify/Convert/NURBS Curve to Bezier"],
    "geomToBBox": ["Modify/Convert/Geometry to Bounding Box"], "polyDisc": ["Create/Polygon Primitives/Polygon Disc"],
    "polyGear": ["Create/Polygon Primitives/Gear"], "polyPrimitive": ["Create/Polygon Primitives/Soccer Ball"],
    "distanceDimension": ["Create/Measure Tools/Distance Tool"], "annotate": ["Create/Annotation..."],
    "polyCreateFacet": ["Mesh Tools/Create Polygon"], "polyMergeFacet": ["Mesh Tools/Make Hole"],
    "insertJoint": ["Skeleton/Insert Joints"], "removeJoint": ["Skeleton/Remove Joints"], "connectJoint": ["Skeleton/Connect Joint"],
    "disconnectJoint": ["Skeleton/Disconnect Joint"], "reroot": ["Skeleton/Reroot Skeleton"],
    "pointOnPolyConstraint": ["Constrain/Point On Poly"], "pointCurveConstraint": ["Deform/Point On Curve"],
    "duplicateCurve": ["Curves/Duplicate Surface Curves"], "hardenPointCurve": ["Curves/CV Hardness"],
    "fitBspline": ["Curves/Fit B-spline"], "curveIntersect": ["Curves/Intersect"], "duplicateSurface": ["Surfaces/Duplicate NURBS Patch"],
    "attachSurface": ["Surfaces/Attach"], "detachSurface": ["Surfaces/Detach"], "closeSurface": ["Surfaces/Open/Close"],
    "bevelPlus": ["Surfaces/Bevel Plus"], "jointDisplayScale": ["Display/Animation/Joint Size..."], "color": ["Display/Wireframe Color..."],
    "bakePartialHistory": ["Edit/Delete by Type/Non-Deformer History"], "dagPose": ["Skin/Go to Bind Pose"],
    # maya.mel.eval("<runtime command>") in a scenario (key "mel:<first word>")
    "mel:GrowPolygonSelectionRegion": ["Select/Grow"], "mel:ShrinkPolygonSelectionRegion": ["Select/Shrink"],
    "mel:InvertSelection": ["Select/Inverse"], "mel:Rivet": ["Constrain/Rivet"],
    "mel:InitializeSkinLayers": ["Skin/Initialize Skin Layers"], "mel:DeleteSkinLayers": ["Skin/Delete Skin Layers"],
    "mel:RemoveConstraintTarget": ["Constrain/Remove Target"], "mel:CreateWrap": ["Deform/Wrap"],
    "mel:CreateShrinkWrap": ["Deform/ShrinkWrap"], "mel:searchReplaceNames": ["Modify/Search and Replace Names..."],
    "mel:CreateCameraAim": ["Create/Cameras/Camera and Aim"], "mel:CreateCameraAimUp": ["Create/Cameras/Camera, Aim and Up"],
    "mel:ProximityPin": ["Constrain/Proximity Pin"], "mel:ClosestPointOn": ["Constrain/Closest Point"],
    "mel:ConvertInstanceToObject": ["Modify/Convert/Instance to Object"],
    "mel:performSmoothMeshPreviewToPolygon": ["Modify/Convert/Smooth Mesh Preview to Polygons"],
    "mel:CreateJiggleDeformer": ["Deform/Jiggle/Jiggle Deformer"],
}

# batch 8: (command, regex on the rest of the call's line, menu paths) for items one command serves with different flags
FLAG_PATHS = [
    ("setKeyframe", r"breakdown=True|bd=True", ["Key/Set Breakdown Key"]),
    ("setKeyframe", r"insert=True|i=True", ["Key/Insert Key"]),
    ("setKeyframe", r"animated=True", ["Key/Set Key on Animated"]),
    ("cutKey", r"clear=True|cl=True", ["Key/Delete Keys", "Edit/Keys/Delete Keys"]),
    ("cutKey", r"^(?!.*(clear|cl)=True)", ["Key/Cut Keys"]), ("copyKey", r"", ["Key/Copy Keys"]), ("pasteKey", r"", ["Key/Paste Keys"]),
    ("bakeResults", r"", ["Edit/Keys/Bake Simulation"]),
    ("nonLinear", r"type=.bend", ["Deform/Nonlinear/Bend"]), ("nonLinear", r"type=.twist", ["Deform/Nonlinear/Twist"]),
    ("nonLinear", r"type=.flare", ["Deform/Nonlinear/Flare"]), ("nonLinear", r"type=.sine", ["Deform/Nonlinear/Sine"]),
    ("nonLinear", r"type=.squash", ["Deform/Nonlinear/Squash"]), ("nonLinear", r"type=.wave", ["Deform/Nonlinear/Wave"]),
    ("showHidden", r"all=True|a=True", ["Display/Show/All"]), ("showHidden", r"^(?!.*(all|a)=True)", ["Display/Show/Show Selection"]),
    ("toggle", r"template=True", ["Display/Object Display/Template"]),
    ("toggle", r"localAxis=True", ["Display/Transform Display/Local Rotation Axes"]),
    ("polyNormalPerVertex", r"(freezeNormal|fn)=True(?!.*q=True)", ["Mesh Display/Lock Normals"]),
    ("polyNormalPerVertex", r"(unFreezeNormal|ufn)=True", ["Mesh Display/Unlock Normals"]),
    ("polyNormalPerVertex", r"xyz=", ["Mesh Display/Set Vertex Normal"]),
    ("polySoftEdge", r"(angle|a)=30\b", ["Mesh Display/Soften/Harden Edges"]),
    ("polyNormal", r"normalMode=2|nm=2", ["Mesh Display/Conform"]),
    ("polySpinEdge", r"offset=-1|of=-1", ["Edit Mesh/Spin Edge Backward"]),
    ("polyMapCut", r"", ["UV/Cut UV Edges"]), ("polySlideEdge", r"", ["Mesh Tools/Slide Edge"]),
    ("polyConnectComponents", r"", ["Mesh Tools/Connect"]),
    ("polyChipOff", r"dup=True|duplicate=True", ["Edit Mesh/Duplicate"]),
    ("polyChipOff", r"dup=False|duplicate=False", ["Edit Mesh/Extract"]),
    ("copySkinWeights", r"mirrorMode|mm=", ["Skin/Mirror Skin Weights"]),
    ("skinPercent", r"pruneWeights|prw=", ["Skin/Prune Small Weights"]),
    ("skinPercent", r"resetToDefault|rtd=", ["Skin/Reset Default Weights"]),
    ("skinCluster", r"addInfluence|ai=", ["Skin/Edit Influences/Add Influence"]),
    ("skinCluster", r"removeInfluence|ri=", ["Skin/Edit Influences/Remove Influence"]),
    ("skinCluster", r"forceNormalizeWeights|fnw=", ["Skin/Normalize Weights/Normalize Weights"]),
    ("ikHandle", r"ikSplineSolver", ["Skeleton/Create IK Spline Handle"]),
    ("ikHandle", r"disableHandles|dh=True", ["Skeleton/Disable Selected IK Handles"]),
    ("ikHandle", r"enableHandles|eh=True", ["Skeleton/Enable Selected IK Handles"]),
    ("joint", r"setPreferredAngles|spa=True", ["Skeleton/Set Preferred Angle"]),
    ("joint", r"assumePreferredAngles|apa=True", ["Skeleton/Assume Preferred Angle"]),
    ("delete", r"(constructionHistory|ch)=True", ["Edit/Delete by Type/History"]),
    ("matchTransform", r"\bpos=True", ["Modify/Match Transformations/Match Translation"]),
    ("matchTransform", r"\brot=True", ["Modify/Match Transformations/Match Rotation"]),
    ("matchTransform", r"\bscl=True", ["Modify/Match Transformations/Match Scaling"]),
    ("matchTransform", r"\bpiv=True", ["Modify/Match Transformations/Match Pivots"]),
    ("xform", r"zeroTransformPivots|ztp=True", ["Modify/Zero Pivot"]),
    ("parent", r"world=True|w=True", ["Edit/Unparent"]), ("group", r"empty=True|em=True", ["Create/Empty Group"]),
    ("duplicate", r"smartTransform=True|st=True", ["Edit/Duplicate with Transform"]),
    ("curve", r"bezier=True", ["Create/Curve Tools/Bezier Curve Tool"]),
    ("curve", r"\bep=", ["Create/Curve Tools/EP Curve Tool"]),
    ("curve", r"^(?!.*(bezier=True|\bep=)).*\bp=", ["Create/Curve Tools/CV Curve Tool"]),
    ("select", r"(clear|cl)=True", ["Select/Deselect All"]), ("select", r"hierarchy=True|hi=True", ["Select/Hierarchy"]),
    ("playbackOptions", r"loop=.once", ["Playback/Playback Looping/Once"]),
    ("playbackOptions", r"loop=.oscillate", ["Playback/Playback Looping/Oscillate"]),
    ("playbackOptions", r"loop=.continuous", ["Playback/Playback Looping/Continuous"]),
    ("polyColorSet", r"create=True", ["Mesh Display/Create Empty Set"]),
    ("polyColorSet", r"delete=True", ["Mesh Display/Delete Current Set"]),
    ("polyColorSet", r"rename=True", ["Mesh Display/Rename Current Set..."]),
    ("polySuperShape", r"SuperEllipse", ["Create/Polygon Primitives/Super Ellipse"]),
    ("polySuperShape", r"SphericalHarmonics", ["Create/Polygon Primitives/Spherical Harmonics"]),
    ("polySuperShape", r"UltraShape", ["Create/Polygon Primitives/Ultra Shape"]),
]


# batch 9: editor menu items (UV Editor, Graph Editor, Dope Sheet, Hypershade) served by the same commands, and
# commands existing scenarios already call
for _c, _ps in {
        "polyAutoProjection": ["UV Editor/Create/Automatic"], "polyPlanarProjection": ["UV Editor/Create/Planar"],
        "polyCylindricalProjection": ["UV Editor/Create/Cylindrical"],
        "polySphericalProjection": ["UV Editor/Create/Spherical"],
        "polyContourProjection": ["UV Editor/Create/Contour Stretch"], "polyMapCut": ["UV Editor/Cut/Sew/Cut"],
        "polyMapSew": ["UV Editor/Cut/Sew/Sew"], "polyMapSewMove": ["UV Editor/Cut/Sew/Move and Sew"],
        "polyMergeUV": ["UV Editor/Cut/Sew/Merge"], "u3dAutoSeam": ["UV Editor/Cut/Sew/Auto Seams"],
        "u3dLayout": ["UV Editor/Modify/Layout"], "u3dUnfold": ["UV Editor/Modify/Unfold"],
        "u3dOptimize": ["UV Editor/Modify/Optimize"], "polyNormalizeUV": ["UV Editor/Modify/Normalize"],
        "polyFlipUV": ["UV Editor/Modify/Flip"], "polyStraightenUVBorder": ["UV Editor/Modify/Straighten Border"],
        "snapKey": ["Graph Editor/Edit/Snap", "Dope Sheet/Edit/Snap"],
        "scaleKey": ["Graph Editor/Edit/Scale", "Dope Sheet/Edit/Scale"],
        "createRenderLayer": ["Hypershade/Create/Rendering/Render Layer"],
        "imagePlane": ["Create/Free Image Plane"], "snapshot": ["Visualize/Create Animation Snapshot"],
        "alignCurve": ["Curves/Align"], "controller": ["Control/Tag As Controller"],
        "mel:BakeAllNonDefHistory": ["Edit/Delete All by Type/Non-Deformer History"],
        "mel:ConvertSelectionToVertices": ["UV Editor/Select/Convert Selection/To Vertices"],
        "mel:ConvertSelectionToEdges": ["UV Editor/Select/Convert Selection/To Edges"],
        "mel:ConvertSelectionToFaces": ["UV Editor/Select/Convert Selection/To Faces"],
        "mel:ConvertSelectionToUVs": ["UV Editor/Select/Convert Selection/To UVs"],
        "mel:ConvertSelectionToUVShell": ["UV Editor/Select/Convert Selection/To UV Shell"],
        "mel:ConvertSelectionToUVShellBorder": ["UV Editor/Select/Convert Selection/To UV Shell Border"],
        "mel:ConvertSelectionToUVPerimeter": ["UV Editor/Select/Convert Selection/To UV Perimeter"],
        "mel:ConvertSelectionToUVEdgeLoop": ["UV Editor/Select/Convert Selection/To UV Edge Loop"],
        "mel:ConvertSelectionToVertexPerimeter": ["UV Editor/Select/Convert Selection/To Vertex Perimeter"],
        "mel:ConvertSelectionToEdgePerimeter": ["UV Editor/Select/Convert Selection/To Edge Perimeter"],
        "mel:ConvertSelectionToFacePerimeter": ["UV Editor/Select/Convert Selection/To Face Perimeter"],
        "mel:GrowPolygonSelectionRegion": ["UV Editor/Select/Grow"],
        "mel:ShrinkPolygonSelectionRegion": ["UV Editor/Select/Shrink"],
        "mel:GrowLoopPolygonSelectionRegion": ["UV Editor/Select/Grow Along Loop"],
        "mel:ShrinkLoopPolygonSelectionRegion": ["UV Editor/Select/Shrink Along Loop"]}.items():
    CMD_PATHS[_c] = CMD_PATHS.get(_c, []) + _ps

_Q = r"""["']"""
_TANGENTS = {"auto": "Auto/Auto Span", "autoease": "Auto/Auto Ease", "automix": "Auto/Auto Mix",
             "autocustom": "Auto/Auto Custom", "spline": "Spline", "linear": "Linear", "clamped": "Clamped",
             "step": "Stepped", "stepnext": "Stepped Next", "flat": "Flat", "fixed": "Fixed", "plateau": "Plateau"}
_NOQ = r"^(?!.*\b(q|query|g|global_)=True)"
for _t, _label in _TANGENTS.items():
    _v = "(%s)%s%s" % ("|".join([_Q]), _t, _Q)
    _ge = "Graph Editor/Tangents/"
    FLAG_PATHS += [
        ("keyTangent", _NOQ + r"(?=.*(inTangentType|itt)=)(?=.*(outTangentType|ott)=%s)" % _v, [_ge + _label]),
        ("keyTangent", _NOQ + r"(?!.*(outTangentType|ott)=)(?=.*(inTangentType|itt)=%s)" % _v, [_ge + "In Tangent/" + _label]),
        ("keyTangent", _NOQ + r"(?!.*(inTangentType|itt)=)(?=.*(outTangentType|ott)=%s)" % _v, [_ge + "Out Tangent/" + _label]),
        ("keyTangent", r"\bg=True.*(inTangentType|itt)=%s" % _v, [_ge + "Default In Tangent/" + _label.split("/")[-1]]),
        ("keyTangent", r"\bg=True.*(outTangentType|ott)=%s" % _v, [_ge + "Default Out Tangent/" + _label.split("/")[-1]]),
    ]
for _m, _label in (("cycle", "Cycle"), ("cycleRelative", "Cycle with Offset"), ("oscillate", "Oscillate"),
                   ("linear", "Linear"), ("constant", "Constant")):
    FLAG_PATHS += [("setInfinity", r"(preInfinite|pri)=%s%s%s" % (_Q, _m, _Q), ["Graph Editor/Curves/Pre Infinity/" + _label]),
                   ("setInfinity", r"(postInfinite|poi)=%s%s%s" % (_Q, _m, _Q), ["Graph Editor/Curves/Post Infinity/" + _label])]
for _f, _label in (("euler", "Euler Filter"), ("simplify", "Simplify Curve"), ("resample", "Resample Curve"),
                   ("keyReducer", "Key Reducer Filter"), ("butterworth", "Smooth Filter (Butterworth)"),
                   ("gaussian", "Smooth Filter (Gaussian)"), ("peakRemover", "Peak Removal Filter"),
                   ("keySync", "Key Sync Filter")):
    FLAG_PATHS.append(("filterCurve", r"(filter|f)=%s%s%s" % (_Q, _f, _Q), ["Graph Editor/Curves/" + _label]))
_HS_TYPES = {
    "lambert": "Materials/Lambert", "blinn": "Materials/Blinn", "phong": "Materials/Phong", "phongE": "Materials/Phong E",
    "anisotropic": "Materials/Anisotropic", "standardSurface": "Materials/Standard Surface",
    "openPBRSurface": "Materials/OpenPBR Surface", "surfaceShader": "Materials/Surface Shader",
    "layeredShader": "Materials/Layered Shader", "rampShader": "Materials/Ramp Shader",
    "useBackground": "Materials/Use Background", "shadingMap": "Materials/Shading Map",
    "hairTubeShader": "Materials/Hair Tube Shader", "checker": "2D Textures/Checker", "file": "2D Textures/File",
    "fractal": "2D Textures/Fractal", "grid": "2D Textures/Grid", "mountain": "2D Textures/Mountain",
    "noise": "2D Textures/Noise", "ramp": "2D Textures/Ramp", "water": "2D Textures/Water", "movie": "2D Textures/Movie",
    "psdFileTex": "2D Textures/PSD File", "brownian": "3D Textures/Brownian", "cloud": "3D Textures/Cloud",
    "granite": "3D Textures/Granite", "leather": "3D Textures/Leather", "marble": "3D Textures/Marble",
    "rock": "3D Textures/Rock", "solidFractal": "3D Textures/Solid Fractal", "stucco": "3D Textures/Stucco",
    "volumeNoise": "3D Textures/Volume Noise", "wood": "3D Textures/Wood", "envSky": "Environment Textures/Env Sky",
    "envBall": "Environment Textures/Env Ball", "envCube": "Environment Textures/Env Cube",
    "envSphere": "Environment Textures/Env Sphere", "layeredTexture": "Layered Texture",
    "bump2d": "General Utilities/Bump 2d", "bump3d": "General Utilities/Bump 3d", "condition": "General Utilities/Condition",
    "place2dTexture": "General Utilities/2d Placement", "place3dTexture": "General Utilities/3d Placement",
    "reverse": "General Utilities/Reverse", "samplerInfo": "General Utilities/Sampler Info",
    "setRange": "General Utilities/Set Range", "multiplyDivide": "Math Utilities/Operation/Multiply Divide",
    "plusMinusAverage": "Math Utilities/Operation/Plus Minus Average", "blendColors": "Color Utilities/Blend Colors",
    "clamp": "Color Utilities/Clamp", "contrast": "Color Utilities/Contrast", "gammaCorrect": "Color Utilities/Gamma Correct",
    "hsvToRgb": "Color Utilities/Hsv To Rgb", "rgbToHsv": "Color Utilities/Rgb To Hsv",
    "luminance": "Color Utilities/Luminance", "remapValue": "Color Utilities/Remap Value",
    "remapColor": "Color Utilities/Remap Color", "remapHsv": "Color Utilities/Remap Hsv",
    "blendTwoAttr": "Scalar Utilities/Blend Two Attr", "absolute": "Math Utilities/Operation/Absolute",
    "sum": "Math Utilities/Operation/Sum", "multiply": "Math Utilities/Operation/Multiply",
    "divide": "Math Utilities/Operation/Divide", "lerp": "Math Utilities/Operation/Lerp",
    "lightFog": "Volumetric Materials/Light Fog", "volumeFog": "Volumetric Materials/Volume Fog",
    "volumeShader": "Volumetric Materials/Volume Shader", "envFog": "Volumetric Materials/Env Fog",
    "pointLight": "Lights/Point Light", "spotLight": "Lights/Spot Light",
    "directionalLight": "Lights/Directional Light", "areaLight": "Lights/Area Light"}
for _t, _p in _HS_TYPES.items():
    FLAG_PATHS.append(("shadingNode", r"^\s*%s%s%s" % (_Q, _t, _Q), ["Hypershade/Create/" + _p]))
FLAG_PATHS += [
    ("cutKey", r"(clear|cl)=True", ["Graph Editor/Edit/Delete", "Dope Sheet/Edit/Delete"]),
    ("cutKey", r"^(?!.*(clear|cl)=True)", ["Graph Editor/Edit/Cut", "Dope Sheet/Edit/Cut"]),
    ("copyKey", r"", ["Graph Editor/Edit/Copy", "Dope Sheet/Edit/Copy"]),
    ("pasteKey", r"", ["Graph Editor/Edit/Paste", "Dope Sheet/Edit/Paste"]),
    ("mute", r"^(?!.*\b(disable|d|q|query)=True)", ["Graph Editor/Curves/Mute Channel", "Dope Sheet/Channels/Mute Channel"]),
    ("mute", r"\b(disable|d)=True", ["Graph Editor/Curves/Unmute Channel", "Dope Sheet/Channels/Unmute Channel"]),
    ("keyframe", r"(breakdown|bd)=True(?!.*q=True)", ["Graph Editor/Keys/Convert to Breakdown", "Dope Sheet/Keys/Convert to Breakdown"]),
    ("polyUVSet", r"\bcreate=True", ["UV Editor/UV Sets/Create Empty UV Set"]),
    ("polyUVSet", r"\bdelete=True", ["UV Editor/UV Sets/Delete Current UV Set"]),
    ("polyUVSet", r"\brename=True", ["UV Editor/UV Sets/Rename Current UV Set..."]),
    ("polyUVSet", r"\bcopy=True", ["UV Editor/UV Sets/Copy UVs to UV Set/Copy into New UV Set"]),
    ("polyPinUV", r"\bvalue=1", ["UV Editor/Edit/Pin Selection"]),
    ("polyPinUV", r"\bunpinned=True", ["UV Editor/Edit/Unpin All"]),
    ("polyPinUV", r"\boperation=1", ["UV Editor/Edit/Unpin Selection"]),
    ("polyPinUV", r"\boperation=2", ["UV Editor/Edit/Invert Pinning"]),
    ("polyForceUV", r"unitize=True", ["UV Editor/Modify/Unitize"]),
    ("lightlink", r"^(?!.*shadow=True)(?=.*\bmake=True)", ["Lighting/Shading/Make Light Links"]),
    ("lightlink", r"^(?!.*shadow=True)(?=.*\b(b|break)=True)", ["Lighting/Shading/Break Light Links"]),
    ("lightlink", r"(?=.*shadow=True)(?=.*\bmake=True)", ["Lighting/Shading/Make Shadow Links"]),
    ("lightlink", r"(?=.*shadow=True)(?=.*\b(b|break)=True)", ["Lighting/Shading/Break Shadow Links"]),
    ("character", r"\b(name|n)=", ["Control/Create Character Set"]),
    ("character", r"\b(add|addElement)=", ["Control/Add to Character Set", "Key/Add to Character Set"]),
    ("character", r"\b(remove|rm)=", ["Control/Remove from Character Set", "Key/Remove from Character Set"]),
    ("controller", r"\b(p|parent)=True(?!.*q=True)", ["Control/Parent Controller"]),
]
# batch 10: runtime commands / MEL procedures / commands of the editor menu bars and main-menu items its scenarios
# call (each scenario also lists its paths in PARITY["menu"])
for _c, _ps in {
        "mel:texOrientEdge": ["UV Editor/Modify/Orient Shells to Edges"],
        "mel:DistributeShells": ["UV Editor/Modify/Distribute Shells"],
        "mel:UVUnstackShells": ["UV Editor/Modify/Unstack Shells"], "mel:texGatherShells": ["UV Editor/Modify/Gather Shells"],
        "mel:UVStackSimilarShells": ["UV Editor/Modify/Stack Similar Shells"],
        "mel:texLinearAlignUVs": ["UV Editor/Modify/Linear Align"], "mel:AlignUV": ["UV Editor/Modify/Align"],
        "mel:MatchUVs": ["UV Editor/Modify/Match UVs"], "mel:MapUVBorder": ["UV Editor/Modify/Map Border"],
        "mel:texStraightenShell": ["UV Editor/Modify/Straighten Shell"],
        "mel:LayoutUVAlong": ["UV Editor/Modify/Layout Along"], "mel:UVStraighten": ["UV Editor/Modify/Straighten UVs"],
        "mel:DistributeUVs": ["UV Editor/Modify/Distribute UVs"], "mel:polyRotateUVsByVertex": ["UV Editor/Modify/Cycle"],
        "mel:StitchTogether": ["UV Editor/Cut/Sew/Stitch Together"], "mel:GridUV": ["UV Editor/Cut/Sew/Create Shell (Grid)"],
        "mel:UVNormalBasedProjection": ["UV Editor/Create/Normal-based", "UV/Normal-Based"],
        "mel:DeleteUVs": ["UV Editor/Edit/Delete"], "mel:CopyUVs": ["UV Editor/Edit/Copy"],
        "mel:PasteUVs": ["UV Editor/Edit/Paste"], "mel:SelectUnmappedFaces": ["UV Editor/Select/Unmapped Faces"],
        "mel:SelectUVBorderComponents": ["UV Editor/Select/Texture Borders"],
        "mel:CreateBlendShape": ["Shape Editor/Create/Blend Shape Deformer"],
        "mel:AddTargetShape": ["Shape Editor/Create/Add Target"],
        "mel:AddSelectionAsTargetShape": ["Shape Editor/Create/Add Selection as Target"],
        "mel:KeyBlendShapeTargetsWeight": ["Key/Set Blend Shape Target Weight Keys"],
        "mel:CreateSweepMesh": ["Create/Sweep Mesh"], "mel:SelectAllImagePlanes": ["Select/All by Type/Image Planes"],
        "mel:ConvertSelectionToShellBorder": ["Select/Convert Selection/To Shell Border"],
        "mel:DisableConstraints": ["Modify/Evaluate Nodes/Constraints"],
        "mel:DisableIKSolvers": ["Modify/Evaluate Nodes/IK Solvers"],
        "mel:DisableAll": ["Modify/Evaluate Nodes/Ignore All"], "mel:EnableAll": ["Modify/Evaluate Nodes/Evaluate All"],
        "mel:PolygonClearClipboard": ["Mesh/Clipboard Actions/Clear Clipboard"],
        "mel:PolySmartBevel": ["Edit Mesh/Smart Bevel"], "mel:SmartExtrude": ["Edit Mesh/Smart Extrude"],
        "mel:OffsetEdgeLoopTool": ["Mesh Tools/Offset Edge Loop"],
        "mel:SetKeyframeForVertexColor": ["Mesh Display/Set Keyframe for Vertex Color"],
        "mel:CreateTextureDeformer": ["Deform/Texture"], "mel:Solidify": ["Deform/Solidify"],
        "mel:CopyVertexWeights": ["Skin/Copy Vertex Weights"], "mel:PasteVertexWeights": ["Skin/Paste Vertex Weights"],
        "mel:WeightHammer": ["Skin/Hammer Skin Weights"], "mel:SubstituteGeometry": ["Skin/Substitute Geometry"],
        "mel:GoToNextDrivenKey": ["Key/Set Driven Key/Go to Next"],
        "mel:GoToPreviousDrivenKey": ["Key/Set Driven Key/Go to Previous"],
        "mel:ConnectNodeToIKFK": ["Key/IK/FK Keys/Connect to IK/FK"], "mel:MoveIKtoFK": ["Key/IK/FK Keys/Move IK to FK"],
        "mel:MergeCharacterSet": ["Key/Merge Character Sets"], "mel:DeleteAllClips": ["Edit/Delete All by Type/Clips"],
        "bufferCurve": ["Graph Editor/Curves/Buffer Curve/Snapshot"], "sculptTarget": ["Shape Editor/Shapes/Rebuild Target"],
        "polyCopyUV": ["UV Editor/UV Sets/Copy UVs to UV Set/map1"]}.items():
    CMD_PATHS[_c] = CMD_PATHS.get(_c, []) + _ps
FLAG_PATHS += [
    ("selectKey", r"(unsnappedKeys|uk)=True", ["Graph Editor/Edit/Select Unsnapped", "Dope Sheet/Edit/Select Unsnapped"]),
    ("bufferCurve", r"(swap|sw)=True", ["Graph Editor/Curves/Swap Buffer Curve"]),
    ("keyTangent", r"\bg=True.*(weightedTangents|wt)=True", ["Graph Editor/Curves/Default Tangent Weight/Weighted Tangents"]),
    ("keyTangent", r"\bg=True.*(weightedTangents|wt)=False", ["Graph Editor/Curves/Default Tangent Weight/Non-weighted Tangents"]),
    ("blendShape", r"(flipTarget|ft)=", ["Shape Editor/Shapes/Flip Target"]),
    ("blendShape", r"(mirrorTarget|mt)=", ["Shape Editor/Shapes/Mirror Target"]),
    ("blendShape", r"(inBetween|ib)=True", ["Shape Editor/Create/Add Selection as In-Between Target"]),
    ("hyperShade", r"\bsmn=True|shaderNetworksSelectMaterialNodes=True", ["Hypershade/Edit/Select Materials from Objects"]),
    ("clip", r"(scheduleClip|sc)=", ["Trax Editor/Create/Animation Clip"]),
    ("cluster", r"\b(pr|prune)=True", ["Deform/Prune Membership/Cluster"]),
    ("lattice", r"\b(pr|prune)=True", ["Deform/Prune Membership/Lattice"]),
]
# parity reports read besides report.md (rows report.md lacks): the coverage batches that don't rewrite report.md
EXTRA_REPORTS = ["report_batch9.md", "report_batch10.md", "report_batch11.md", "report_batch12.md", "report_batch13.md",
                 "report_batch14.md", "report_batch15.md", "report_batch16.md", "report_batch17.md",
                 "report_batch18.md", "report_batch19.md", "report_ui_rows.md", "report_groom.md", "report_mash.md", "report_arnold.md"]


def scenario_paths(name):
    """Menu paths a scenario exercises: the hand-written map, else the cmds commands its file calls."""
    if name in SCENARIO_PATHS:
        return SCENARIO_PATHS[name]
    f = PROJ / "parity" / "scenarios" / (name.split("@")[0] + ".py")
    if not f.exists():
        return []
    text = f.read_text()
    called = set(re.findall(r"cmds\.([A-Za-z0-9_]+)\(", text))
    called |= {"mel:" + w for w in re.findall(r"mel\.eval\(\s*[\'\"]([A-Za-z0-9_]+)", text)}
    paths = {p for c in called for p in CMD_PATHS.get(c, [])}
    for cmd, rx, ps in FLAG_PATHS:            # flag-specific items (batch 8)
        for m in re.finditer(r"cmds\.%s\((.*)$" % cmd, text, re.M):
            if re.search(rx, m.group(1)):
                paths.update(ps)
    paths.update(_header(text).get("menu", []))   # explicit menu paths in the header (batch 8: PARITY["menu"])
    return sorted(paths)


def _header(text):
    """A scenario's PARITY dict (also when it spans several lines)."""
    m = re.search(r"^PARITY = (.*)$", text, re.M)
    if not m:
        return {}
    try:
        return ast.literal_eval(m.group(1))
    except (ValueError, SyntaxError):
        pass
    try:
        for node in ast.parse(text).body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "PARITY" for t in node.targets):
                return ast.literal_eval(node.value)
    except (ValueError, SyntaxError):
        pass
    return {}


def parse_report(path):
    """{scenario: {"result", "diffs", "path", "issues", "details"}} from parity/report.md."""
    text = path.read_text() if path.exists() else ""
    out = {}
    for m in re.finditer(r"^\| (\S+) \| (PASS|FAIL|ERROR|SKIP|LIMIT|UNVERIFIED)\w* \| (\d+) \| ([^|]*)\| ([^|]*)\|", text, re.M):
        out[m.group(1)] = {"result": m.group(2), "diffs": int(m.group(3)), "path": m.group(4).strip(),
                           "issues": m.group(5).strip(), "details": ""}
    for m in re.finditer(r"^### (\S+): (\w+)\n(.*?)(?=^### |\Z)", text, re.M | re.S):
        if m.group(1) in out:
            lines = [ln.strip("- ").strip() for ln in m.group(3).strip().splitlines() if ln.strip()]
            out[m.group(1)]["details"] = "\n".join(lines[:12])
    return out


def main():
    menus = json.load(open(ROOT / "kit_menu_items.json"))
    more = json.load(open(ROOT / "kit_editor_items_hotkeys.json"))
    parity = parse_report(PROJ / "parity" / "report.md")
    for extra in EXTRA_REPORTS:
        for k, v in parse_report(PROJ / "parity" / extra).items():
            parity.setdefault(k, v)

    by_path = {}
    for sc in parity:
        for p in scenario_paths(sc):
            by_path.setdefault(p, []).append(sc)

    items = []
    for r in menus + more["editor_items"]:
        scs = by_path.get(r["path"], [])
        res = [parity[s]["result"] for s in scs if s in parity]
        verdict = ("untested" if not res else "match" if all(x == "PASS" for x in res)
                   else "partial" if "PASS" in res else "differs")
        items.append({"kind": "menu", "id": r["path"], "group": r["menu"], "set": r["menu_set"],
                      "kit": r["kit_status"], "note": r["note"], "option_box": r["option_box"],
                      "parity": verdict, "scenarios": scs})

    for h in more["hotkeys"]:
        st = h.get("status")
        kit = {"KIT": "runs", "IC": "runs", "NO": "greyed-noted", "MAC": "mac-only", "STEP": "planned"}.get(st, "unreviewed")
        items.append({"kind": "hotkey", "id": f'{h.get("maya_key", "")}: {h.get("label") or h.get("command")}',
                      "group": (h.get("category") or "").split(".")[-1], "set": h.get("context", ""),
                      "kit": kit, "note": h.get("note") or h.get("status_text") or "", "option_box": False,
                      "parity": "untested", "scenarios": []})

    gaps = []
    for r in csv.DictReader(open(PROJ / "reference" / "kit-issues" / "kit_issues.csv")):
        if r["resolution"] in GAP_RES or (r["n"] in ("470", "474", "475")):
            scs = [s for s, v in parity.items() if f"#{r['n']}" in v["issues"].replace(" ", "").split(",")]
            res = [parity[s]["result"] for s in scs]
            gaps.append({"n": int(r["n"]), "title": r["title"], "area": r["area"], "resolution": r["resolution"],
                         "maya": r["maya_behaviour"], "kit": r["kit_behaviour"], "note": r["resolution_note"],
                         "scenarios": scs,
                         "parity": "untested" if not res else ("match" if all(x == "PASS" for x in res) else "differs")})

    # Maya 2027 live UI (maya_dump_ui.py run in GUI Maya): which items still exist, which are new
    live_path = ROOT / "maya2027_ui.json"
    if live_path.exists():
        live = json.load(open(live_path))
        norm = lambda p: re.sub(r"\s+", " ", p.replace("...", "").replace("\u2026", "")).strip().lower()
        maya_items = {}
        for ms, rows_ in live["menu_sets"].items():
            for it in rows_:
                maya_items.setdefault(norm(it["path"]), (it, ms))
        skip = re.compile(r"^(Hotbox |File/Recent |Edit/(Undo|Redo) \"|.*No .* (Defined|available)|.*menuItem\d+)")
        kit_norm = set()
        for i in items:
            if i["kind"] == "menu" and i["set"] != "Editor menus":
                kit_norm.add(norm(i["id"]))
                i["maya2027"] = "yes" if norm(i["id"]) in maya_items else "not in 2027 menus"
        for k, (it, ms) in sorted(maya_items.items()):
            if k in kit_norm or skip.match(it["path"]):
                continue
            items.append({"kind": "menu", "id": it["path"], "group": it["path"].split("/")[0],
                          "set": {"modelingMenuSet": "Modeling", "riggingMenuSet": "Rigging", "animationMenuSet": "Animation",
                                  "dynamicsMenuSet": "FX", "renderingMenuSet": "Rendering"}.get(it.get("menu_set"), "Common"),
                          "kit": "missing", "note": "New or runtime-built in Maya 2027; not in the kit's menu data yet.",
                          "option_box": it.get("option_box", False), "parity": "untested", "scenarios": [], "maya2027": "new"})
        def keytext(h):
            mods = [m for m in ("ctl", "alt") if m in h["mods"]]
            k = h["key"]
            shift = len(k) == 1 and k.isalpha() and k.isupper()
            parts = (["Ctrl"] if "ctl" in mods else []) + (["Alt"] if "alt" in mods else []) + (["Shift"] if shift else [])
            return "+".join(parts + [k.upper() if len(k) == 1 else k])
        live_keys = {keytext(h): h["name"] for h in live["hotkeys"]}
        for i in items:
            if i["kind"] == "hotkey":
                kt = i["id"].split(":")[0].strip()
                i["maya2027"] = "default in 2027" if kt in live_keys else "not a 2027 default"
        maya_version_live = f'{live["maya"]} ({live["cut"]})'
    else:
        maya_version_live = ""

    # UI layer (parity/ui): how each item's window / option box / tool compares with GUI Maya's
    ui_path = PROJ / "parity" / "ui" / "ui_summary.json"
    ui_rows = json.load(open(ui_path)) if ui_path.exists() else []
    ui = {}
    for r in ui_rows:
        ui.setdefault(r["path"], {})[r["kind"]] = r["verdict"]
    for i in items:
        if i["kind"] == "menu" and i["id"] in ui:
            i["ui"] = ui[i["id"]]

    scen = [{"name": k, **v, "menu_paths": scenario_paths(k)} for k, v in sorted(parity.items())]

    menu_items = [i for i in items if i["kind"] == "menu"]
    summary = {
        "menu_total": len(menu_items),
        "menu_runs": sum(i["kit"] == "runs" for i in menu_items),
        "hotkeys_total": sum(i["kind"] == "hotkey" for i in items),
        "hotkeys_runs": sum(i["kind"] == "hotkey" and i["kit"] == "runs" for i in items),
        "scenarios": len(scen), "scenarios_pass": sum(s["result"] == "PASS" for s in scen),
        "tested_items": sum(i["parity"] != "untested" for i in items),
        "matching_items": sum(i["parity"] == "match" for i in items),
        "gaps": len(gaps),
        "missing_2027": sum(i.get("maya2027") == "new" for i in items),
        "maya_live": maya_version_live,
        "ui_compared": sum(1 for r in ui_rows if r["verdict"] in ("match", "differs")),
        "ui_match": sum(1 for r in ui_rows if r["verdict"] == "match"),
        "ui_targets": len(ui_rows),
    }
    (ROOT / "page").mkdir(exist_ok=True)
    data = {"summary": summary, "items": items, "gaps": gaps, "scenarios": scen,
            "maya_version": re.search(r"Maya golden: ([^(]+)", (PROJ / "parity" / "report.md").read_text()).group(1).strip()
            if (PROJ / "parity" / "report.md").exists() else ""}
    (ROOT / "page" / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    with open(ROOT / "master_list.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kind", "id", "group", "set", "kit_status", "parity", "scenarios", "note"])
        for i in items:
            w.writerow([i["kind"], i["id"], i["group"], i["set"], i["kit"], i["parity"], " ".join(i["scenarios"]), i["note"]])
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
