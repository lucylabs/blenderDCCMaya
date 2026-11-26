"""orientConstraint -mo of a rotated cube to a rotated locator, then the locator rotates further."""
PARITY = {"issues": [280, 168], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.rotate(0, 45, 0, loc)
cube = cmds.polyCube()[0]
cmds.rotate(20, 0, 0, cube)
out_con = cmds.orientConstraint(loc, cube, maintainOffset=True)
cmds.rotate(0, 90, 30, loc)
out_ro = cmds.xform(cube, q=True, ws=True, ro=True)
out_r = cmds.getAttr(cube + ".rotate")[0]
