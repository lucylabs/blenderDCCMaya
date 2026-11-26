"""Constrain > Motion Paths > Attach to Motion Path (pathAnimation, follow, start 1 end 24): position at 12."""
PARITY = {'tol': {'pos': 0.001, 'out': 0.001}, 'skip': [], 'menu': ['Constrain/Motion Paths/Attach to Motion Path']}

import maya.cmds as cmds

crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (3, 0, 0), (6, 2, 0), (9, 0, 0)])
c = cmds.polyCube(n="box")[0]
out_mp = cmds.pathAnimation(c, c=crv, follow=True, startTimeU=1, endTimeU=24)
cmds.currentTime(12)
out_p = cmds.xform(c, q=True, ws=True, t=True)
