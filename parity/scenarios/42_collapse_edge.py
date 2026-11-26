"""Edit Mesh > Collapse on one top edge of a cube (polyCollapseEdge)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyCollapseEdge(cube + ".e[1]", ch=1)
