"""Display > Object Display > Bounding Box / No Bounding Box (toggle -boundingBox -state)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Object Display/Bounding Box', 'Display/Object Display/No Bounding Box']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.toggle(a, boundingBox=True, state=True)
shape = cmds.listRelatives(a, shapes=True)[0]
out_on = cmds.toggle(a, q=True, boundingBox=True)
cmds.toggle(a, boundingBox=True, state=False)
out_off = cmds.toggle(a, q=True, boundingBox=True)
