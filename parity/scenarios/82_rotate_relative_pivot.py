"""rotate -r 0 90 0 -p 1 0 0 on a cube at the origin, then rotate -r -os on a child."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.rotate(0, 90, 0, cube, r=True, p=(1, 0, 0))
out_t = cmds.getAttr(cube + ".translate")[0]
out_r = cmds.getAttr(cube + ".rotate")[0]
ball = cmds.polyCube(n="child")[0]
cmds.parent(ball, cube)
cmds.rotate(0, 0, 30, ball, r=True, os=True)
out_child_r = cmds.getAttr(ball + ".rotate")[0]
out_child_ro_ws = cmds.xform(ball, q=True, ws=True, ro=True)
