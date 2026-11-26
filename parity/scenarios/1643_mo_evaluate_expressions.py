"""Modify > Evaluate Nodes > Expressions off (DisableExpressions): time changes leave the expression's channel; restored after."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Expressions']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.expression(s="box.translateY = frame * 0.5;", n="ex")
cmds.currentTime(2)
mel.eval("DisableExpressions")
cmds.currentTime(10)
out_off = cmds.getAttr(c + ".translateY")
mel.eval("EnableExpressions")   # Maya keeps the state in the session: restore it
cmds.currentTime(12)
out_on = cmds.getAttr(c + ".translateY")
