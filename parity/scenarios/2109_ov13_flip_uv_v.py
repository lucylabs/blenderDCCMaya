"""UV Editor > Modify > Flip (polyFlipUV -flipType 1: vertical) of a plane's UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Flip']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
cmds.polyFlipUV(p + ".map[*]", flipType=1)
