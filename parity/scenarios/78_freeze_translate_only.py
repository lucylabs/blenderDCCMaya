"""Freeze Transformations translate only (makeIdentity -a 1 -t 1) on a moved, rotated, scaled cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(0, 30, 0, cube)
cmds.scale(1, 2, 1, cube)
cmds.makeIdentity(cube, apply=True, t=1, r=0, s=0, n=0)
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
out_rp = cmds.xform(cube, q=True, ws=True, rp=True)
