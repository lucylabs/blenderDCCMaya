"""Modify > Search and Replace Names (searchReplaceNames pCube box all): transforms and shapes."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

import maya.mel as mel

for _ in range(3):
    cmds.polyCube()
cmds.polySphere()
mel.eval('searchReplaceNames "pCube" "box" "all"')
out_transforms = sorted(n for n in cmds.ls(type="transform") if n not in ("persp", "top", "front", "side"))
out_shapes = sorted(cmds.ls(type="mesh"))
