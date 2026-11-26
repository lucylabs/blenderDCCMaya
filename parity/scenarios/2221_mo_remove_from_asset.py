"""Modify > Asset > Remove from Asset (container -edit -removeNode) of the cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Remove from Asset']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, addNode=[c])
cmds.container(ct, edit=True, removeNode=[a])
out_nodes = sorted(cmds.container(ct, q=True, nodeList=True) or [])
