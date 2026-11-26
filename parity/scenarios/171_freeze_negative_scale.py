"""Modify > Freeze Transformations with Preserve Normals (makeIdentity -pn 1) on a cube scaled -1 in X: normals and winding."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(2, 0, 0, cube)
cmds.scale(-1, 1, 2, cube)
cmds.makeIdentity(cube, apply=True, t=1, r=1, s=1, n=0, pn=1)
out_s = cmds.getAttr(cube + ".scale")[0]
out_opposite = cmds.getAttr(cube + ".opposite")
