"""Edit Mesh > Bevel (polyBevel3 as the menu echoes it, default options) on the 4 top edges of a default cube."""
PARITY = {"issues": [16], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyBevel3(cube + ".e[1]", cube + ".e[2]", cube + ".e[6]", cube + ".e[7]", fraction=0.5, offsetAsFraction=True, autoFit=True, depth=1, mitering=0, miterAlong=0, chamfer=True, segments=1, worldSpace=True, smoothingAngle=30, subdivideNgons=True, mergeVertices=True, mergeVertexTolerance=0.0001, miteringAngle=180, angleTolerance=180, ch=1)
