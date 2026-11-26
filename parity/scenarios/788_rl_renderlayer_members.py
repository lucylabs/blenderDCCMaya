"""editRenderLayerMembers: add ballB, remove boxA from layer bg; members queried after each."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]

cmds.createRenderLayer(a, name="bg", noRecurse=True)
cmds.editRenderLayerMembers("bg", b, noRecurse=True)
out_added = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
cmds.editRenderLayerMembers("bg", a, remove=True)
out_removed = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
