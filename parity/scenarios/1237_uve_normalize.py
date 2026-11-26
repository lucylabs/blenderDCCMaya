"""UV Editor > Modify > Normalize (polyNormalizeUV, defaults) after a planar projection."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Normalize']}

import maya.cmds as cmds

c = cmds.polyCube(n="box", w=4)[0]
cmds.polyPlanarProjection(c + ".f[*]", md="z")
out_node = cmds.polyNormalizeUV(c + ".f[*]")
