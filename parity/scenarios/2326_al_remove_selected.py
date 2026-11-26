"""Layer Editor > Animation Layers > Remove Selected Objects (animLayer -edit -removeAttribute of the cube's channels)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Animation Layers/Remove Selected Objects']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.select(a)
L = cmds.animLayer("AL1", addSelectedObjects=True)
cmds.select(c)
cmds.animLayer(L, e=True, addSelectedObjects=True)
for at in cmds.animLayer(L, q=True, attribute=True):
    if at.startswith(a + "."):
        cmds.animLayer(L, e=True, removeAttribute=at)
out_a = sorted(cmds.animLayer(L, q=True, attribute=True))
