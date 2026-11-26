"""UV Editor > Create > Planar (polyPlanarProjection, defaults) on a sphere."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Planar']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=12, sy=8)[0]
out_node = cmds.polyPlanarProjection(s + ".f[*]")
out_n = cmds.polyEvaluate(s, uvcoord=True)
