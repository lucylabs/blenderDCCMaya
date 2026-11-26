"""Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Child Anchor (UnpublishChildAnchor) after publishing it."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Child Anchor']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.select(c)
mel.eval("PublishChildAnchor")
cmds.select(c)
mel.eval("UnpublishChildAnchor")
out_root = cmds.container(ct, q=True, publishAsRoot=True)
out_par = cmds.container(ct, q=True, publishAsParent=True)
out_chi = cmds.container(ct, q=True, publishAsChild=True)
out_pn = cmds.container(ct, q=True, publishName=True)
