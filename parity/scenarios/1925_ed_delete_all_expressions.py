"""Edit > Delete All by Type > Non-particle Expressions (DeleteAllExpressions: delete -all -expressions)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Non-particle Expressions']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
cmds.expression(s="box.translateY = frame * 0.5;", n="ex1")
cmds.expression(s="box2.translateX = frame;", n="ex2")
mel.eval("DeleteAllExpressions")
out_ex = cmds.ls(type="expression")
cmds.currentTime(10)
out_y = cmds.getAttr(b + ".translateY")
