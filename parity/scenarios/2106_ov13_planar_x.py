"""UV > Planar (polyPlanarProjection -mapDirection x) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Planar']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyPlanarProjection(b + ".f[0:5]", mapDirection="x")
