"""Add Divisions linear: polySubdivideFacet -sbm 1 -duv 2 -dvv 3 on the top face."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polySubdivideFacet(cube + ".f[1]", subdMethod=1, divisionsU=2, divisionsV=3, mode=0, ch=1)
