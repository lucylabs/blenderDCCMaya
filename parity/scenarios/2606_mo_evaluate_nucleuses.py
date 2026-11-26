"""Modify > Evaluate Nodes > nucleuses off, then on (doEnableNodeItems false / true nucleus)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/nucleuses']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
nu = cmds.ls(type="nucleus")[0]
mel.eval("doEnableNodeItems false nucleus")
out_off = cmds.getAttr(nu + ".enable")
mel.eval("doEnableNodeItems true nucleus")
out_on = cmds.getAttr(nu + ".enable")
