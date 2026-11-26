"""Render Setup (legacy) > Create Layer from Selected (createRenderLayer -makeCurrent) of two objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render Layer Editor/Layers/Create Layer from Selected']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.select(a, c)
rl = cmds.createRenderLayer(name="RL1", makeCurrent=True)
out_rl = rl
out_cur = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)
out_m = sorted(cmds.editRenderLayerMembers(rl, q=True, fullNames=False) or [])
