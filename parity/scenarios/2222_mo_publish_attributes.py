"""Modify > Asset > Publish Attributes (container -publishAndBind box.translateX boxTx)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Publish Attributes']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, publishAndBind=[a + ".translateX", "boxTx"])
out_bind = cmds.container(ct, q=True, bindAttr=True)
out_pub = cmds.container(ct, q=True, publishName=True)
