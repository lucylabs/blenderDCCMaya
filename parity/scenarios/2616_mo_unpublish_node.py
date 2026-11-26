"""Modify > Asset > Unpublish Node (UnpublishNode) of a node published as 'pub'."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Unpublish Node']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.containerPublish(ct, publishNode=("pub", ""))
cmds.containerPublish(ct, bindNode=("pub", a))
cmds.select(a)
mel.eval("UnpublishNode")
out_pn = cmds.containerPublish(ct, q=True, publishNode=True)
out_bn = cmds.containerPublish(ct, q=True, bindNode=True)
