"""parentConstraint without offset of a cube to a moved, rotated locator: the cube snaps to it."""
PARITY = {"issues": [280], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(2, 1, 0, loc)
cmds.rotate(45, 0, 0, loc)
cube = cmds.polyCube()[0]
cmds.move(0, 0, 3, cube)
out_con = cmds.parentConstraint(loc, cube)
out_ws = cmds.xform(cube, q=True, ws=True, t=True)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
