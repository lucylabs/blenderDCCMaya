"""Modify > Asset > Advanced Assets > Node Unpublishing > Unpublish Selection Transform (UnpublishRootTransform)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Advanced Assets/Node Unpublishing/Unpublish Selection Transform']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.select(a)
mel.eval("PublishRootTransform")
out_before = cmds.container(ct, q=True, publishAsRoot=True)
cmds.select(a)
mel.eval("UnpublishRootTransform")
out_root = cmds.container(ct, q=True, publishAsRoot=True)
