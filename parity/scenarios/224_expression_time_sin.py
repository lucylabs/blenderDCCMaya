"""expression with time and sin (rotateY = sin(time) * 45; translateX = time * 2) at 24 fps."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.expression(s="pCube1.rotateY = sin(time) * 45;\npCube1.translateX = time * 2;")
out_vals = []
for f in (1, 12, 36):
    cmds.currentTime(f)
    out_vals.append([cmds.getAttr(cube + ".rotateY"), cmds.getAttr(cube + ".translateX")])
