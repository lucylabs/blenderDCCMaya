"""Layer Editor > Animation layer Solo (animLayer -edit -solo on)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Animation Layers/Solo Layer']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.select(a)
L = cmds.animLayer("AL1", addSelectedObjects=True)
cmds.animLayer(L, e=True, solo=True)
out_s = cmds.animLayer(L, q=True, solo=True)
