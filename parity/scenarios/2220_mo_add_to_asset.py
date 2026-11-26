"""Modify > Asset > Add to Asset (container -edit -addNode) of the sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Asset/Add to Asset']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
ct = cmds.container(n="asset1", addNode=[a])
cmds.container(ct, edit=True, addNode=[c])
out_nodes = sorted(cmds.container(ct, q=True, nodeList=True) or [])
out_find = cmds.container(q=True, findContainer=[c])
