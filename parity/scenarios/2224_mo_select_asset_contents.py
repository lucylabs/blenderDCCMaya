"""Modify > Asset > Select Asset Contents (select the asset's members)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Select Asset Contents']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, addNode=[c])
cmds.select(clear=True)
cmds.select(cmds.container(ct, q=True, nodeList=True))
out_sel = sorted(cmds.ls(sl=True))
