"""Legacy render layer: createRenderLayer boxA -name bg -noRecurse: layers and members."""
PARITY = {"issues": [101, 123], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]

out_layer = cmds.createRenderLayer(a, name="bg", noRecurse=True)
out_layers = sorted(cmds.ls(type="renderLayer"))
out_members = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
