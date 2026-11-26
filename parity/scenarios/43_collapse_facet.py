"""Collapse on the top face of a cube (polyCollapseFacet): the face becomes one vertex."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyCollapseFacet(cube + ".f[1]", ch=1)
