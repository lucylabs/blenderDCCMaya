"""Maya ASCII: parent (maintain offset), point (offset, weight 0.5), orient, scale and aim constraints"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube(n="drv")[0]
cmds.move(1, 2, 3, a)
cmds.rotate(10, 20, 30, a)
cmds.scale(1, 2, 1, a)
o = cmds.polySphere(n="pc")[0]
cmds.move(5, 0, 0, o)
cmds.parentConstraint(a, o, mo=True, n="pcon")
p = cmds.polyCone(n="pt")[0]
cmds.pointConstraint(a, p, offset=(0, 1, 0), w=0.5)
r = cmds.polyCylinder(n="ori")[0]
cmds.orientConstraint(a, r)
s = cmds.polyPlane(n="sc")[0]
cmds.scaleConstraint(a, s)
m = cmds.polyTorus(n="aim")[0]
cmds.move(-3, 0, 0, m)
cmds.aimConstraint(a, m, aim=(0, 1, 0), u=(1, 0, 0), wut="scene")
cmds.select(clear=True)
