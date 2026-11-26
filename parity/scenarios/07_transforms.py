"""move / rotate / scale a cube, change rotateOrder, query xform in world and object space."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(1, 2, 3, cube)
cmds.rotate(10, 20, 30, cube)
cmds.scale(1, 2, 3, cube)
out_t_ws = cmds.xform(cube, q=True, ws=True, t=True)
out_ro_xyz = cmds.xform(cube, q=True, ws=True, ro=True)
cmds.setAttr(cube + ".rotateOrder", 2)          # zxy: same values, new orientation
out_ro_ws_zxy = cmds.xform(cube, q=True, ws=True, ro=True)
out_matrix_ws = cmds.xform(cube, q=True, ws=True, m=True)
cmds.move(0, 1, 0, cube, r=True)
cmds.rotate(0, 15, 0, cube, r=True)
out_translate = cmds.getAttr(cube + ".translate")[0]
out_rotate = cmds.getAttr(cube + ".rotate")[0]
out_bbox = cmds.xform(cube, q=True, bb=True)
