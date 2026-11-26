"""Modify > Asset > Publish Connections (PublishConnections) of the selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Publish Connections']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
l = cmds.spaceLocator(n="drv")[0]
cmds.connectAttr(l + ".tx", a + ".tx")
cmds.select(ct)
mel.eval("PublishConnections")
out_bind = cmds.container(ct, q=True, bindAttr=True)
out_root = cmds.container(ct, q=True, publishAsRoot=True)
out_par = cmds.container(ct, q=True, publishAsParent=True)
out_chi = cmds.container(ct, q=True, publishAsChild=True)
out_pn = cmds.container(ct, q=True, publishName=True)
