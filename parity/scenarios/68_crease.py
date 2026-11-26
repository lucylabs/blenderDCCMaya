"""Edit Mesh > Crease: polyCrease value 2 on the 4 top edges of a cube and query it."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["creases"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyCrease(cube + ".e[1]", cube + ".e[2]", cube + ".e[6]", cube + ".e[7]", value=2)
out_query = cmds.polyCrease(cube + ".e[1]", query=True, value=True)
