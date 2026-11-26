"""Edit Mesh > Bevel on the whole object (polyBevel3 -fraction 0.2 -segments 2) on a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c, fraction=0.2, segments=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
