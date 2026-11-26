"""polyBevel3 -chamfer 0 -segments 3 -depth 1 on the four top edges of a cube."""
PARITY = {'limit': 'chamfer-off bevel strip order', "issues": [368], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyBevel3(m + '.e[1]', m + '.e[2]', m + '.e[6]', m + '.e[7]', fraction=0.3, segments=3, chamfer=False)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
