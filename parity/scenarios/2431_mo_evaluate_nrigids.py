"""Modify > Evaluate Nodes > nRigids off, then on (doEnableNodeItems false / true nRigid)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/nRigids']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("nClothMakeCollide")
n = cmds.ls(type="nRigid")[0]
mel.eval("doEnableNodeItems false nRigid")
out_off = cmds.getAttr(n + ".isDynamic")
mel.eval("doEnableNodeItems true nRigid")
out_on = cmds.getAttr(n + ".isDynamic")
