"""Arnold attributes on mesh, NURBS curve and surface shapes (aiSubdivType / Iterations, aiOpaque, visibility, aiDispHeight, curve aiRenderCurve ...), defaults and setAttr."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def ai_attrs(n):
    """The Arnold (ai*) attributes MtoA adds to Maya node ``n``: [names, {name: [type, value]}, keyable ai names]."""
    names = [a for a in (cmds.listAttr(n) or []) if a.startswith("ai")]
    values = {}
    for a in names:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return [names, values, [a for a in (cmds.listAttr(n, keyable=True) or []) if a.startswith("ai")]]

cube = cmds.polyCube(n="box")[0]
shape = cmds.listRelatives(cube, s=True)[0]
out_mesh = ai_attrs(shape)
for a, v in (("aiSubdivType", 1), ("aiSubdivIterations", 2), ("aiOpaque", False), ("aiDispHeight", 0.5),
             ("aiVisibleInDiffuseReflection", False), ("aiSelfShadows", False), ("aiMatte", True),
             ("aiDispZeroValue", 0.1), ("aiSubdivAdaptiveMetric", 2)):
    cmds.setAttr(shape + "." + a, v)
out_mesh_set = {a: cmds.getAttr(shape + "." + a) for a in ("aiSubdivType", "aiSubdivIterations", "aiOpaque",
                                                            "aiDispHeight", "aiVisibleInDiffuseReflection",
                                                            "aiSelfShadows", "aiMatte", "aiDispZeroValue",
                                                            "aiSubdivAdaptiveMetric")}
crv = cmds.circle(n="ring")[0]
cshape = cmds.listRelatives(crv, s=True)[0]
out_curve = ai_attrs(cshape)
cmds.setAttr(cshape + ".aiRenderCurve", True)
cmds.setAttr(cshape + ".aiCurveWidth", 0.25)
out_curve_set = [cmds.getAttr(cshape + ".aiRenderCurve"), cmds.getAttr(cshape + ".aiCurveWidth")]
srf = cmds.sphere(n="dome")[0]
out_surface = ai_attrs(cmds.listRelatives(srf, s=True)[0])
