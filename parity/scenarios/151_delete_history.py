"""Edit > Delete by Type > History (delete -ch) after polySmooth and polyExtrudeFacet: history gone, shape kept."""
PARITY = {"issues": [18, 369], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyExtrudeFacet(cube + ".f[1]", ltz=1)
cmds.polySmooth(cube, dv=1)
cmds.delete(cube, constructionHistory=True)
out_hist = [h for h in (cmds.listHistory(cube) or []) if cmds.nodeType(h) != "mesh"]
