"""Modify > Evaluate Nodes > Global Stitch off, then on (doEnableNodeItems false / true globalstitch)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Global Stitch']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]
b = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]
cmds.move(2.1, 0, 0, b)
gs = cmds.globalStitch(a, b)[-1]
mel.eval("doEnableNodeItems false globalstitch")
out_off = cmds.getAttr(gs + ".nodeState")
mel.eval("doEnableNodeItems true globalstitch")
out_on = cmds.getAttr(gs + ".nodeState")
