"""Displacement modifier displacement 0.25, offset 0.5, scale 2."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Interactive Groom Editor'], 'dump': ['xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared"}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
mod = cmds.createNode("xgmModifierDisplacement")
cmds.connectAttr("sculpt.outSplineData", mod + ".inSplineData")
cmds.connectAttr(mod + ".outSplineData", "groom_Shape.inSplineData", force=True)
cmds.setAttr(mod + ".displacement", 0.25)
cmds.setAttr(mod + ".offset", 0.5)
cmds.setAttr(mod + ".scale", 2.0)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
