"""Layer Editor > Layers > Select Objects in Layer (select the layer's members)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layers/Select Objects in Layer']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(a, k, name="L1", noRecurse=True)
cmds.select(clear=True)
cmds.select(cmds.editDisplayLayerMembers("L1", q=True))
out_sel = sorted(cmds.ls(sl=True))
