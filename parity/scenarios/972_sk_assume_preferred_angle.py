"""Skeleton > Assume Preferred Angle (joint -edit -assumePreferredAngles -children)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Assume Preferred Angle']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
cmds.setAttr(j2 + ".preferredAngle", 0, 0, 40, type="double3")
cmds.rotate(0, 0, 5, j2)
cmds.joint(j1, edit=True, assumePreferredAngles=True, children=True)
out_r = cmds.getAttr(j2 + ".rotate")[0]
