"""UV Editor > Modify > Flip vertical, local (polyFlipUV -flipType 1 -local) on one face."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Flip']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyFlipUV(c + ".f[1]", flipType=1, local=True)
