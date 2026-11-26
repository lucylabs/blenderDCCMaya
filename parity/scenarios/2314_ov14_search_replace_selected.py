"""Modify > Search and Replace Names (searchReplaceNames pCube box selected) of two selected cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Search and Replace Names...']}

import maya.cmds as cmds
import maya.mel as mel

for _ in range(3):
    cmds.polyCube()
cmds.select("pCube1", "pCube3")
mel.eval('searchReplaceNames "pCube" "box" "selected"')
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_s = sorted(cmds.ls(type="mesh"))
