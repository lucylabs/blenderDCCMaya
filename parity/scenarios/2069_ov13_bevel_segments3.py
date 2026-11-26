"""Edit Mesh > Bevel (polyBevel3 -segments 3 -fraction 0.3) on one cube edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
out_n = cmds.polyBevel3(b + ".e[0]", fraction=0.3, segments=3)
