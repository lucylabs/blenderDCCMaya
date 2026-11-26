"""group, parent (keeps world position), parent -w; xform world vs object space."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

box = cmds.polyCube(n="box")[0]
ball = cmds.polySphere()[0]
cmds.move(5, 0, 0, box)
cmds.move(0, 3, 0, ball)
grp = cmds.group(box, ball)
out_group = grp
cmds.move(0, 0, 2, grp)
cmds.rotate(0, 45, 0, grp)
cyl = cmds.polyCylinder()[0]
cmds.move(1, 1, 1, cyl)
cmds.parent(cyl, box)
out_cyl_ws = cmds.xform(cyl, q=True, ws=True, t=True)
out_cyl_os = cmds.xform(cyl, q=True, os=True, t=True)
out_cyl_ro_ws = cmds.xform(cyl, q=True, ws=True, ro=True)
out_box_ws = cmds.xform(box, q=True, ws=True, t=True)
out_box_os = cmds.xform(box, q=True, os=True, t=True)
cmds.parent(ball, world=True)
out_ball_t = cmds.getAttr(ball + ".translate")[0]
out_ball_r = cmds.getAttr(ball + ".rotate")[0]
out_children = cmds.listRelatives(grp, children=True)
