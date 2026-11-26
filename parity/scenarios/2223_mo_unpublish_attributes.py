"""Modify > Asset > Unpublish Attributes (container -unbindAndUnpublish) of a published attribute."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Unpublish Attributes']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, publishAndBind=[a + ".translateX", "boxTx"])
cmds.container(ct, edit=True, publishAndBind=[a + ".translateY", "boxTy"])
cmds.container(ct, edit=True, unbindAndUnpublish=a + ".translateX")
out_bind = cmds.container(ct, q=True, bindAttr=True)
