"""Modify > Match Transformations > Match All (matchTransform) of a cube onto a moved, rotated, scaled locator."""
PARITY = {"issues": [338], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
loc = cmds.spaceLocator()[0]
cmds.move(1, 2, 3, loc)
cmds.rotate(10, 20, 30, loc)
cmds.scale(2, 2, 2, loc)
cmds.matchTransform(cube, loc, position=True, rotation=True, scale=True)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]
