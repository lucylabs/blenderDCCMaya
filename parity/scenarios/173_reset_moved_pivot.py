"""Modify > Reset Transformations (makeIdentity without -apply) on a cube with a moved pivot."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.xform(cube, ws=True, piv=(1, 1, 1))
cmds.move(2, 3, 0, cube, r=True)
cmds.rotate(0, 45, 0, cube)
cmds.makeIdentity(cube, apply=False, t=1, r=1, s=1)
out_rp = cmds.xform(cube, q=True, ws=True, rp=True)
