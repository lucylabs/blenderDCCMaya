"""Display > Wireframe Color (color -userDefined 3) on a cube: user colour index."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Wireframe Color...']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.color(a, userDefined=3)
shape = cmds.listRelatives(a, shapes=True)[0]
out_ud = [cmds.getAttr(a + ".useObjectColor"), cmds.getAttr(a + ".objectColor")]
