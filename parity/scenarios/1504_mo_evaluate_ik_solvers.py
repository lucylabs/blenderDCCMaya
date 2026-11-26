"""Modify > Evaluate Nodes > IK Solvers off (DisableIKSolvers): the handle moved leaves the chain; restored after."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/IK Solvers']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 1), n="j2")
j3 = cmds.joint(p=(0, 8, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, n="ik1")[0]
mel.eval("DisableIKSolvers")
cmds.move(2, 6, 1, h)
out_rot = [round(v, 4) for v in cmds.getAttr(j1 + ".rotate")[0]]
mel.eval("EnableIKSolvers")   # Maya keeps the state in the session: restore it
