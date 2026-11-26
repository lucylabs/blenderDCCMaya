"""UV Editor > Modify > Flip (polyFlipUV, horizontal) on all cube UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Flip']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyFlipUV(c + ".map[*]", flipType=0)
