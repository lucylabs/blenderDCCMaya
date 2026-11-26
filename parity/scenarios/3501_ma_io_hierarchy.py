"""Maya ASCII: nested groups (group of a sphere and a group with a cylinder), each level moved and rotated (scene of 301_io_hierarchy)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

sph = cmds.polySphere(r=1, sx=8, sy=6)[0]
cyl = cmds.polyCylinder(r=0.5, h=2, sx=8)[0]
cmds.move(0, 1, 0, cyl)
inner = cmds.group(cyl, n="innerGrp")
cmds.rotate(0, 0, 30, inner)
cmds.move(2, 0, 0, inner)
outer = cmds.group(sph, inner, n="outerGrp")
cmds.move(0, 3, -2, outer)
cmds.rotate(0, 45, 0, outer)
cmds.select(clear=True)
