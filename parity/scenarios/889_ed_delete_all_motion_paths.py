"""Edit > Delete All by Type > Motion Paths (delete -all -motionPaths)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete All by Type/Motion Paths']}

import maya.cmds as cmds

crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (3, 0, 0), (6, 2, 0), (9, 0, 0)])
c = cmds.polyCube(n="box")[0]
cmds.pathAnimation(c, c=crv, startTimeU=1, endTimeU=24)
cmds.currentTime(12)
cmds.delete(all=True, motionPaths=True)
out_mp = cmds.ls(type="motionPath")
