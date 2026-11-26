"""editRenderLayerGlobals -currentRenderLayer bg and back: current layer queried."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]

cmds.createRenderLayer(a, name="bg", noRecurse=True)
cmds.editRenderLayerGlobals(currentRenderLayer="bg")
out_current = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)
cmds.editRenderLayerGlobals(currentRenderLayer="defaultRenderLayer")
out_back = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)
