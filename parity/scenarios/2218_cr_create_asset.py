"""Create > Asset > Create Asset (container -addNode, the selected objects)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Asset/Create Asset']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
cmds.select(a, c)
ct = cmds.container(addNode=cmds.ls(sl=True))
out_ct = ct
out_type = cmds.nodeType(ct)
out_nodes = sorted(cmds.container(ct, q=True, nodeList=True) or [])
