"""Edit Mesh > Poke (polyPoke -localTranslateZ 0.5) on the top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Poke']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyPoke(b + ".f[1]", localTranslateZ=0.5)
