"""polyExtrudeFacet on two cube faces with keepFacesTogether off, offset 0.1, localTranslateZ 0.5."""
PARITY = {"issues": [378, 418], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyExtrudeFacet(cube + ".f[1]", cube + ".f[4]", keepFacesTogether=False, offset=0.1, localTranslateZ=0.5)
