"""Layer Editor > Animation layer Lock (animLayer -edit -lock on)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Animation Layers/Lock Layer']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.select(a)
L = cmds.animLayer("AL1", addSelectedObjects=True)
cmds.animLayer(L, e=True, lock=True)
out_l = cmds.animLayer(L, q=True, lock=True)
