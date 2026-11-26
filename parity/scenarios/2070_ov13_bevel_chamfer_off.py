"""Edit Mesh > Bevel (polyBevel3 -chamfer 0 -segments 2) on one cube edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyBevel3(b + ".e[0]", fraction=0.4, segments=2, chamfer=False)
