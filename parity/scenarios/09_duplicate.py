"""duplicate, then move / rotate the copy relative (what Duplicate Special's offset does), twice."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
cmds.move(1, 0, 0, a)
b = cmds.duplicate(a)[0]
cmds.move(2, 0, 0, b, r=True)
cmds.rotate(0, 30, 0, b, r=True)
c = cmds.duplicate(b)[0]
cmds.move(2, 0, 0, c, r=True)
cmds.rotate(0, 30, 0, c, r=True)
out_names = [a, b, c]
out_c_t = cmds.getAttr(c + ".translate")[0]
out_c_r = cmds.getAttr(c + ".rotate")[0]
