"""UV Editor > Modify > Straighten Border (polyStraightenUVBorder, defaults) on a sphere cap."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Straighten Border']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyPlanarProjection(s + ".f[0:15]", md="y")
out_node = cmds.polyStraightenUVBorder(s + ".map[*]")
