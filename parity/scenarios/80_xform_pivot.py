"""xform -piv (1 0 0) on a cube, then rotate 90 Y around it: translate, pivots, world points."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.xform(cube, piv=(1, 0, 0))
cmds.rotate(0, 90, 0, cube)
out_t = cmds.getAttr(cube + ".translate")[0]
out_rp_ws = cmds.xform(cube, q=True, ws=True, rp=True)
out_sp_ws = cmds.xform(cube, q=True, ws=True, sp=True)
out_piv_os = cmds.xform(cube, q=True, os=True, piv=True)
