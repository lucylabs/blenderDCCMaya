"""UV Editor > Modify > Rotate 90 (polyEditUV -angle 90 about the UV centre) on one face."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Rotate']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyEditUV(c + ".map[0:3]", pivotU=0.5, pivotV=0.125, angle=90)
