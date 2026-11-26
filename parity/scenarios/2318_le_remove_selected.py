"""Layer Editor > Layers > Remove Selected Objects (editDisplayLayerMembers defaultLayer <selection>)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layers/Remove Selected Objects']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(a, c, k, name="L1", noRecurse=True)
cmds.select(c)
cmds.editDisplayLayerMembers("defaultLayer", cmds.ls(sl=True), noRecurse=True)
out_m = sorted(cmds.editDisplayLayerMembers("L1", q=True, fullNames=False) or [])
