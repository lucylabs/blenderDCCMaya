"""makeIdentity -apply (Freeze Transformations), makeIdentity without -apply (Reset), xform -cp (Center Pivot)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs", "edge_ids"]}  # UVs: see 01_poly_cube; sphere edge ids: see 02

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(0, 45, 0, cube)
cmds.scale(2, 2, 2, cube)
cmds.makeIdentity(cube, apply=True, t=1, r=1, s=1, n=0)
out_cube_rp_ws = cmds.xform(cube, q=True, ws=True, rp=True)

ball = cmds.polySphere()[0]
cmds.move(4, 0, 0, ball)
cmds.rotate(30, 0, 0, ball)
cmds.scale(1, 3, 1, ball)
cmds.makeIdentity(ball, apply=False, t=1, r=1, s=1)

cyl = cmds.polyCylinder()[0]
cmds.move(3, 1, 0, cyl)
cmds.makeIdentity(cyl, apply=True, t=1)
out_cyl_rp_frozen = cmds.xform(cyl, q=True, ws=True, rp=True)
cmds.xform(cyl, cp=True)
out_cyl_rp_centered = cmds.xform(cyl, q=True, ws=True, rp=True)
out_cyl_t = cmds.getAttr(cyl + ".translate")[0]
