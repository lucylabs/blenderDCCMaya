"""Create > Curve Tools > Three Point Circular Arc (the tool's makeThreePointCircularArc node) through three points."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Curve Tools/Three Point Circular Arc'], 'dump': ['nurbs']}

import maya.cmds as cmds

arc = cmds.createNode("makeThreePointCircularArc", n="arc3")
cmds.setAttr(arc + ".pt1", 0, 0, 0)
cmds.setAttr(arc + ".pt2", 2, 2, 0)
cmds.setAttr(arc + ".pt3", 4, 0, 0)
shp = cmds.createNode("nurbsCurve", n="arcShape")
cmds.connectAttr(arc + ".outputCurve", shp + ".create")
out_len = round(cmds.arclen(shp), 4)
out_r = round(cmds.getAttr(arc + ".radius"), 4)
