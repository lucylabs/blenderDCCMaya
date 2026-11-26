"""Freeze Transformations rotate only (makeIdentity -a 1 -r 1) on a moved, rotated, scaled cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(10, 30, 0, cube)
cmds.scale(1, 2, 1, cube)
cmds.makeIdentity(cube, apply=True, t=0, r=1, s=0, n=0)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_s = cmds.getAttr(cube + ".scale")[0]
