"""Layer Editor > Animation Layers > Add Selected Objects (animLayer -edit -addSelectedObjects) of the sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Animation Layers/Add Selected Objects']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.select(a)
L = cmds.animLayer("AL1", addSelectedObjects=True)
cmds.select(c)
cmds.animLayer(L, e=True, addSelectedObjects=True)
out_a = sorted(cmds.animLayer(L, q=True, attribute=True))
