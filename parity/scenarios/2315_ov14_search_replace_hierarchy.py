"""Modify > Search and Replace Names (searchReplaceNames _L _R hierarchy) of a selected group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Search and Replace Names...']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.group(empty=True, n="arm_L")
a = cmds.polyCube(n="hand_L")[0]
cmds.parent(a, g)
cmds.polyCube(n="leg_L")
cmds.select(g)
mel.eval('searchReplaceNames "_L" "_R" "hierarchy"')
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
