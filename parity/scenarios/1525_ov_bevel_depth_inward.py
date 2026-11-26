"""Edit Mesh > Bevel, Depth -1 (polyBevel3 -depth -1 -segments 2 -fraction 0.4) on one cube edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", depth=-1, segments=2, fraction=0.4)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
