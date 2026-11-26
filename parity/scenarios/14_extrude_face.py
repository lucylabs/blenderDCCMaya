"""polyExtrudeFacet on the top face (f[1]) with localTranslateZ 1."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyExtrudeFacet(cube + ".f[1]", localTranslateZ=1)
out_history = cmds.listHistory(cube, pruneDagObjects=True)
