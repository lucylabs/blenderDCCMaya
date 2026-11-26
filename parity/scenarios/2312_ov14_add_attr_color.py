"""Modify > Add Attribute (addAttr float3 -usedAsColor with three children)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Add Attribute...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.addAttr(b, ln="tint", at="float3", usedAsColor=True)
for ch in "RGB":
    cmds.addAttr(b, ln="tint" + ch, at="float", parent="tint")
cmds.setAttr(b + ".tint", 1, 0.5, 0.25, type="float3")
out_v = cmds.getAttr(b + ".tint")
out_c = cmds.attributeQuery("tint", node=b, usedAsColor=True)
