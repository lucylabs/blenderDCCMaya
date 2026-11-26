"""Edit Mesh > Add Divisions (polySubdivideFacet -divisions 2 -mode 1: triangles) on a cube face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Add Divisions']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySubdivideFacet(b + ".f[1]", divisions=2, mode=1)
