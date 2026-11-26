"""Layer Editor > Animation Layers > Create Empty Layer (animLayer) twice: names and parents."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Animation Layers/Create Empty Layer']}

import maya.cmds as cmds

l1 = cmds.animLayer()
l2 = cmds.animLayer()
out_l = [l1, l2]
out_p = [cmds.animLayer(n, q=True, parent=True) for n in (l1, l2)]
out_root = cmds.animLayer(q=True, root=True)
