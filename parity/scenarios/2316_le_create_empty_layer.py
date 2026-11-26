"""Layer Editor > Layers > Create Empty Layer (createDisplayLayer -empty -name L1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layers/Create Empty Layer']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.select(a)
out_l = cmds.createDisplayLayer(empty=True, name="L1")
out_m = sorted(cmds.editDisplayLayerMembers("L1", q=True, fullNames=False) or [])
out_layers = sorted(cmds.ls(type="displayLayer"))
