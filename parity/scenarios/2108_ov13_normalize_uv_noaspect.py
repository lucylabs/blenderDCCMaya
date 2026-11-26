"""UV Editor > Modify > Normalize (polyNormalizeUV -normalizeType 1 -preserveAspectRatio 0) of a planar-mapped cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Normalize']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyPlanarProjection(b + ".f[0:5]", mapDirection="z")
cmds.polyNormalizeUV(b + ".map[*]", normalizeType=1, preserveAspectRatio=False)
