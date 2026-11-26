"""Modify > Add Attribute (addAttr -niceName -softMinValue -softMaxValue, keyable)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Add Attribute...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.addAttr(b, ln="blendAmt", nn="Blend Amount", at="double", smn=0, smx=5, dv=1, k=True)
out_nn = cmds.attributeQuery("blendAmt", node=b, niceName=True)
out_smx = cmds.attributeQuery("blendAmt", node=b, softMax=True)
cmds.setAttr(b + ".blendAmt", 8)
out_v = cmds.getAttr(b + ".blendAmt")
