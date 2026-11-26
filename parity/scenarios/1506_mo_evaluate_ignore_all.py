"""Modify > Evaluate Nodes > Ignore All then Evaluate All (DisableAll / EnableAll) with a constrained cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Ignore All', 'Modify/Evaluate Nodes/Evaluate All']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="driver")[0]
b = cmds.polyCube(n="follower")[0]
cmds.pointConstraint(a, b)
mel.eval("DisableAll")
cmds.move(3, 2, 1, a)
out_off = cmds.xform(b, q=True, ws=True, t=True)
mel.eval("EnableAll")
out_on = cmds.xform(b, q=True, ws=True, t=True)
