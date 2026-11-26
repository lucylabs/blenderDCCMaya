"""Edit Mesh > Bevel, Width Type Distance (polyBevel3 -offsetAsFraction 0 -offset 0.25, 2 segments) on one cube edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", offsetAsFraction=False, offset=0.25, segments=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
