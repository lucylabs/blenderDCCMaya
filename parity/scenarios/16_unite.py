"""polyUnite of two cubes (result name), then delete history on the result."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
out_unite = cmds.polyUnite(a, b)
cmds.delete(out_unite[0], constructionHistory=True)
out_left = cmds.ls(type="transform")
