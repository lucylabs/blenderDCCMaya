"""Skeleton > Set Preferred Angle (joint -edit -setPreferredAngles -children) after bending j2."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Set Preferred Angle']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
cmds.rotate(0, 0, 30, j2)
cmds.joint(j1, edit=True, setPreferredAngles=True, children=True)
out_pa = cmds.getAttr(j2 + ".preferredAngle")[0]
