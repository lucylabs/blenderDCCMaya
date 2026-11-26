"""move -r -os and move -r -ws on a rotated cube: translate after each."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.rotate(0, 45, 0, cube)
cmds.move(1, 0, 0, cube, r=True, os=True)
out_t_os = cmds.getAttr(cube + ".translate")[0]
cmds.move(1, 0, 0, cube, r=True, ws=True)
out_t_ws = cmds.getAttr(cube + ".translate")[0]
cmds.move(0, 0, 2, cube, r=True, objectSpace=True, worldSpaceDistance=True)
out_t_wsd = cmds.getAttr(cube + ".translate")[0]
