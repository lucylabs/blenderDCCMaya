#!/usr/bin/env python3
"""uirest lane: tool-context scenarios 4200-4219. Each reads one Maya tool's Tool Settings through its context
command on the tool's own context (the one the menu item starts: "Move", "jointContext", ...), edits some of them
from a script and reads them back, then puts the edited ones back. Contexts exist only in GUI Maya (headless mayapy
has none), so the goldens come from gui_record.py (golden_gui/, copied to golden/). The kit answers through its
cmds look-alike, bound to the kit tool's settings.

    python3 tools/gen_uirest_ctx.py        # writes scenarios/42xx_ctx_*.py
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# (number, name, menu paths, context command, context name, flags read, edits)
SPECS = [
    (4200, "move", ["Modify/Transformation Tools/Move Tool"], "manipMoveContext", "Move",
     ["mode", "snap", "snapValue", "snapRelative", "preserveChildPosition", "preserveUV", "tweakMode",
      "xformConstraint", "constrainAlongNormal", "snapComponentsRelative", "snapLiveFaceCenter", "snapLivePoint",
      "pinPivot", "bakePivotOri", "pivotOriHandle", "orientJointEnabled", "interactiveUpdate"],
     {"mode": 0, "snap": True, "snapValue": 0.5, "preserveChildPosition": True, "tweakMode": True,
      "preserveUV": True}),
    (4201, "rotate", ["Modify/Transformation Tools/Rotate Tool"], "manipRotateContext", "Rotate",
     ["mode", "snap", "snapValue", "snapRelative", "preserveChildPosition", "preserveUV", "tweakMode",
      "centerTrackball", "modifyTranslation", "useCenterPivot", "useManipPivot", "useObjectPivot",
      "xformConstraint", "pinPivot"],
     {"mode": 1, "snap": True, "snapValue": 45.0, "preserveChildPosition": True}),
    (4202, "scale", ["Modify/Transformation Tools/Scale Tool"], "manipScaleContext", "Scale",
     ["mode", "snap", "snapValue", "snapRelative", "preserveChildPosition", "preserveUV", "tweakMode",
      "preventNegativeScale", "useManipPivot", "useObjectPivot", "xformConstraint"],
     {"mode": 2, "snap": True, "snapValue": 0.25, "preventNegativeScale": False}),
    (4203, "insert_edge_loop", ["Mesh Tools/Insert Edge Loop"], "polySelectEditCtx", "polySelectEditContext",
     ["absoluteOffset", "autoComplete", "adjustEdgeFlow", "divisions", "fixQuads", "insertWithEdgeFlow", "mode",
      "smoothingAngle", "splitType", "useEqualMultiplier"],
     {"divisions": 4, "fixQuads": False, "insertWithEdgeFlow": True, "smoothingAngle": 60.0, "splitType": 2}),
    (4204, "ik_handle", ["Skeleton/Create IK Handle"], "ikHandleCtx", "ikHandleContext",
     ["autoPriorityH", "forceSolverH", "priorityH", "poWeightH", "stickyH", "snapHandleH", "solverTypeH",
      "weightH"],
     {"solverTypeH": "ikSCsolver", "stickyH": "sticky", "priorityH": 2, "weightH": 0.5, "poWeightH": 0.5,
      "snapHandleH": False}),
    (4205, "ik_spline", ["Skeleton/Create IK Spline Handle"], "ikSplineHandleCtx", "ikSplineHandleContext",
     ["createCurve", "createRootAxis", "numSpans", "parentCurve", "rootOnCurve", "rootTwistMode",
      "simplifyCurve", "snapCurve", "twistType"],
     {"numSpans": 3, "simplifyCurve": False, "rootTwistMode": True, "twistType": "easeIn", "createCurve": False}),
    (4206, "ep_curve", ["Create/Curve Tools/EP Curve Tool"], "curveEPCtx", "curveContextEP",
     ["degree", "uniform", "bezier"], {"degree": 1, "uniform": False}),
    (4207, "pencil_curve", ["Create/Curve Tools/Pencil Curve Tool"], "curveSketchCtx", "pencilContext",
     ["degree"], {"degree": 1}),
    (4208, "arc3", ["Create/Curve Tools/Three Point Circular Arc"], "threePointArcCtx", "threePointArcContext",
     ["degree", "spans"], {"degree": 1, "spans": 4}),
    (4209, "arc2", ["Create/Curve Tools/Two Point Circular Arc"], "twoPointArcCtx", "twoPointArcContext",
     ["degree", "spans"], {"degree": 1, "spans": 4}),
    (4210, "create_polygon", ["Mesh Tools/Create Polygon"], "polyCreateFacetCtx", "polyCreateFacetContext",
     ["maximumNumberOfPoints", "planarConstraint", "subdivision", "texture"],
     {"subdivision": 3, "texture": 2, "planarConstraint": True, "maximumNumberOfPoints": 4}),
    (4211, "append_polygon", ["Mesh Tools/Append to Polygon"], "polyAppendFacetCtx", "polyAppendFacetContext",
     ["maximumNumberOfPoints", "planarConstraint", "rotate", "subdivision", "texture", "append"],
     {"subdivision": 2, "planarConstraint": True, "rotate": True}),
    (4212, "crease", ["Mesh Tools/Crease Tool"], "polyCreaseCtx", "polyCreaseContext",
     ["extendSelection", "relative"], {"extendSelection": True, "relative": True}),
    (4213, "target_weld", ["Mesh Tools/Target Weld"], "targetWeldCtx", "polyMergeVertexContext",
     ["mergeToCenter", "preserveUV"], {"mergeToCenter": 1, "preserveUV": False}),
    (4214, "sculpt", ["Mesh Tools/Sculpting Tools/Sculpt Tool"], "sculptMeshCacheCtx", "sculptMeshCacheContext",
     ["size", "strength", "inverted", "useGlobalSize", "useScreenSpace", "buildUpRate", "falloffType", "mirror",
      "wholeStroke", "updatePlane", "useSteadyStroke", "steadyStrokeDistance", "minSize", "minStrength",
      "direction", "orientToSurface"],
     {"size": 10.0, "strength": 50.0, "inverted": True, "mirror": 1, "useSteadyStroke": True}),
    (4215, "joint", ["Skeleton/Create Joints"], "jointCtx", "jointContext",
     ["autoJointOrient", "secondaryAxisOrient", "degreeOfFreedomJ", "createIKHandle", "jointAutoLimits",
      "largeBoneLength", "largeBoneRadius", "smallBoneLength", "smallBoneRadius", "scaleCompensateJ", "autoOrientSecondaryAxis",
      "symmetry", "symmetryAxis", "snapHandleH", "solverTypeH", "variableBoneSize"],
     {"autoJointOrient": "yzx", "secondaryAxisOrient": "zup", "degreeOfFreedomJ": "xz", "createIKHandle": True,
      "symmetry": True}),
    (4216, "cv_curve", ["Create/Curve Tools/CV Curve Tool"], "curveCVCtx", "curveContextCV",
     ["degree", "uniform", "bezier"], {"degree": 1, "uniform": False}),
]

TEMPLATE = '''"""Tool context: {title} settings through {cmd} on Maya's context "{ctx}".

The context {menu} starts (made with its factory settings when the tool hasn't run yet): the factory Tool
Settings, then {edited} set from a script and read back, then put back. Contexts exist only in GUI Maya: golden
from gui_record.py (generator: tools/gen_uirest_ctx.py)."""
PARITY = {{"tol": {{}}, "skip": [], "menu": {menus!r}}}

import maya.cmds as cmds

CTX = {ctx!r}
FLAGS = {flags!r}
EDITS = {edits!r}

if not cmds.contextInfo(CTX, exists=True):
    cmds.{cmd}(CTX)


def read():
    return {{f: cmds.{cmd}(CTX, q=True, **{{f: True}}) for f in FLAGS}}


out_default = read()
cmds.{cmd}(CTX, e=True, **EDITS)
out_edited = read()
cmds.{cmd}(CTX, e=True, **{{k: out_default[k] for k in EDITS}})
out_restored = read()
'''


def main():
    for num, name, menus, cmd, ctx, flags, edits in SPECS:
        text = TEMPLATE.format(title=menus[0].split("/")[-1], cmd=cmd, ctx=ctx, menu=menus[0], menus=menus,
                               edited=", ".join(edits), flags=flags, edits=edits)
        path = HERE / "scenarios" / ("%d_ctx_%s.py" % (num, name))
        if path.exists():       # keep a PARITY header edited after generation (limit reasons)
            old = next((ln for ln in path.read_text().splitlines() if ln.startswith("PARITY = ")), None)
            if old:
                text = "\n".join(old if ln.startswith("PARITY = ") else ln for ln in text.splitlines()) + "\n"
        path.write_text(text)
    print("wrote", len(SPECS))


if __name__ == "__main__":
    main()
