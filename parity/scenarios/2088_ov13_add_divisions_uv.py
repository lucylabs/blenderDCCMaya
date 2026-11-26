"""Edit Mesh > Add Divisions (polySubdivideFacet -divisionsU 2 -divisionsV 3, linear) on a cube face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Add Divisions']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySubdivideFacet(b + ".f[1]", divisionsU=2, divisionsV=3, subdMethod=1)
