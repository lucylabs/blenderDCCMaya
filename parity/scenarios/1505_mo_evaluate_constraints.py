"""Modify > Evaluate Nodes > Constraints off (DisableConstraints): a point-constrained cube stays; restored after."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Constraints']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="driver")[0]
b = cmds.polyCube(n="follower")[0]
cmds.pointConstraint(a, b)
mel.eval("DisableConstraints")
cmds.move(3, 2, 1, a)
out_t = cmds.xform(b, q=True, ws=True, t=True)
mel.eval("EnableConstraints")   # Maya keeps the state in the session: restore it
