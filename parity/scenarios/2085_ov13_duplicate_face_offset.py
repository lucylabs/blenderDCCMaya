"""Edit Mesh > Duplicate (polyChipOff -duplicate 1 -ltz 0.5) of the top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Duplicate']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyChipOff(b + ".f[1]", duplicate=True, localTranslateZ=0.5)
