"""Edit Mesh > Bevel options: chamfer off, segments 3, on the 4 top edges of a cube."""
PARITY = {'limit': 'chamfer-off bevel strip order', "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
edges = cmds.ls(cmds.polyListComponentConversion(c + ".f[1]", fromFace=True, toEdge=True), flatten=True)
out_node = cmds.polyBevel3(edges, fraction=0.5, offsetAsFraction=True, segments=3, chamfer=False, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
