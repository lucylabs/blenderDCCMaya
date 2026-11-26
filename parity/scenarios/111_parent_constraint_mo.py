"""parentConstraint -mo of a cube to a moved, rotated locator, then the locator moves and rotates again."""
PARITY = {"issues": [280, 329], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(2, 0, 0, loc)
cmds.rotate(0, 30, 0, loc)
cube = cmds.polyCube()[0]
cmds.move(0, 1, 3, cube)
out_con = cmds.parentConstraint(loc, cube, maintainOffset=True)
cmds.move(2, 2, 0, loc)
cmds.rotate(0, 90, 0, loc)
out_ws = cmds.xform(cube, q=True, ws=True, t=True)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
