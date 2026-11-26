"""Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Parent Anchor (UnpublishParentAnchor) after publishing it."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Parent Anchor']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.select(a)
mel.eval("PublishParentAnchor")
cmds.select(a)
mel.eval("UnpublishParentAnchor")
out_root = cmds.container(ct, q=True, publishAsRoot=True)
out_par = cmds.container(ct, q=True, publishAsParent=True)
out_chi = cmds.container(ct, q=True, publishAsChild=True)
out_pn = cmds.container(ct, q=True, publishName=True)
