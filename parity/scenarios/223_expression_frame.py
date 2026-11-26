"""expression -s (pCube1.translateY = frame * 0.5): translateY at frames 1, 7, 20."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_expr = cmds.expression(s="pCube1.translateY = frame * 0.5;")
out_ty = []
for f in (1, 7, 20):
    cmds.currentTime(f)
    out_ty.append(cmds.getAttr(cube + ".translateY"))
