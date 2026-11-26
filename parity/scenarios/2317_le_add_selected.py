"""Layer Editor > Layers > Add Selected Objects (editDisplayLayerMembers L1 <selection>)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layers/Add Selected Objects']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(empty=True, name="L1")
cmds.select(a, c)
cmds.editDisplayLayerMembers("L1", cmds.ls(sl=True), noRecurse=True)
out_m = sorted(cmds.editDisplayLayerMembers("L1", q=True, fullNames=False) or [])
