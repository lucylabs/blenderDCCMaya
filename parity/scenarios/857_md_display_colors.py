"""Mesh Display > Toggle Display Colors Attribute: the shape's displayColors on."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh Display/Toggle Display Colors Attribute']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(c, r=1, g=0, b=0, a=1)
shape = cmds.listRelatives(c, shapes=True)[0]
cmds.setAttr(shape + ".displayColors", 0)
cmds.setAttr(shape + ".displayColors", 1)
out_dc = cmds.getAttr(shape + ".displayColors")
