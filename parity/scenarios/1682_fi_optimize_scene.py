"""File > Optimize Scene Size (OptimizeScene: cleanUpScene 1, defaults) with empty groups and an unused material."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Optimize Scene Size']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
g1 = cmds.group(empty=True, n="emptyGrp")
g2 = cmds.group(empty=True, n="emptyGrp2")
cmds.parent(g2, g1)
m = cmds.shadingNode("lambert", asShader=True, n="unusedMat")
mel.eval("OptimizeScene")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted(cmds.ls(materials=True))
