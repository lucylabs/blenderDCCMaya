"""Modify > Evaluate Nodes > nCloths off, then on (doEnableNodeItems false / true nCloth)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/nCloths']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
n = cs
mel.eval("doEnableNodeItems false nCloth")
out_off = cmds.getAttr(n + ".isDynamic")
mel.eval("doEnableNodeItems true nCloth")
out_on = cmds.getAttr(n + ".isDynamic")
