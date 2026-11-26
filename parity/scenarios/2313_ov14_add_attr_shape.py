"""Modify > Add Attribute (addAttr long on the shape node, keyable)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Add Attribute...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.addAttr(shp, ln="level", at="long", min=0, max=4, dv=2, k=True)
out_v = cmds.getAttr(shp + ".level")
out_ud = cmds.listAttr(shp, userDefined=True)
out_tr = cmds.listAttr(b, userDefined=True)
