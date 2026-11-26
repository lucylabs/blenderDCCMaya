"""Modify > Asset > Unlock Unpublished Attributes (UnlockContainer) after Lock."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Unlock Unpublished Attributes']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
ct = cmds.container(n="asset1", addNode=[a, c])
cmds.select(ct)
mel.eval("LockContainer")
cmds.select(ct)
mel.eval("UnlockContainer")
out_bb = cmds.getAttr(ct + ".blackBox")
out_lock = cmds.lockNode(ct, q=True, lock=True)
out_al = [cmds.getAttr(a + "." + x, lock=True) for x in ("tx", "ry", "sz")]
