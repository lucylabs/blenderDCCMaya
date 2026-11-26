"""Constrain > Motion Paths > Set Motion Path Key (SetKeyPath) at frames 1 and 10: a path curve and motion path."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Motion Paths/Set Motion Path Key']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
cmds.currentTime(1)
cmds.setKeyPath()
cmds.currentTime(10)
cmds.move(4, 2, 0, b)
cmds.select(b)
cmds.setKeyPath()
cmds.currentTime(1)
out_mp = cmds.ls(type="motionPath")
out_nc = len(cmds.ls(type="nurbsCurve"))
cmds.currentTime(10)
out_p10 = [round(v, 4) for v in cmds.xform(b, q=True, ws=True, t=True)]
cmds.currentTime(1)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
