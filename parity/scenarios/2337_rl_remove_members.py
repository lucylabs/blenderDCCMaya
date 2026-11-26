"""Render Layer Editor > Remove Selected Objects (editRenderLayerMembers -remove) of the sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render Layer Editor/Layers/Remove Selected Objects']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
rl = cmds.createRenderLayer(a, c, name="RL1")
cmds.editRenderLayerMembers(rl, c, remove=True)
out_m = sorted(cmds.editRenderLayerMembers(rl, q=True, fullNames=False) or [])
