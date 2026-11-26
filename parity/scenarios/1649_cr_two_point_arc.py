"""Create > Curve Tools > Two Point Circular Arc (the tool's makeTwoPointCircularArc node) between two points, radius 3."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Curve Tools/Two Point Circular Arc'], 'dump': ['nurbs']}

import maya.cmds as cmds

arc = cmds.createNode("makeTwoPointCircularArc", n="arc2")
cmds.setAttr(arc + ".pt1", 0, 0, 0)
cmds.setAttr(arc + ".pt2", 4, 0, 0)
cmds.setAttr(arc + ".directionVector", 0, 1, 0)
cmds.setAttr(arc + ".radius", 3)
shp = cmds.createNode("nurbsCurve", n="arcShape")
cmds.connectAttr(arc + ".outputCurve", shp + ".create")
out_len = round(cmds.arclen(shp), 4)
