"""Create > Asset > Create Asset with Transform (container -type dagContainer -addNode)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Asset/Create Asset with Transform']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.polyCone(n="cone")
cmds.select(a)
ct = cmds.container(type="dagContainer", addNode=cmds.ls(sl=True))
out_ct = ct
out_type = cmds.nodeType(ct)
out_nodes = sorted(cmds.container(ct, q=True, nodeList=True) or [])
