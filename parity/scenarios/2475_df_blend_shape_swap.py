"""Deform > Blend Shape > Swap (SwapBlendShape) of two blend shape deformers on one mesh."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Blend Shape/Swap'], 'limit': "a Blender mesh has one shape-key stack: the kit can't hold two blendShape deformers on one mesh (bsA, bsB)"}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="base")[0]
t1 = cmds.polyCube(n="t1")[0]
t2 = cmds.polyCube(n="t2")[0]
cmds.move(1, 0, 0, t1 + ".vtx[0]", r=True)
cmds.move(0, 1, 0, t2 + ".vtx[1]", r=True)
bs1 = cmds.blendShape(t1, b, n="bsA")[0]
bs2 = cmds.blendShape(t2, b, n="bsB")[0]
cmds.select(bs1, bs2)
mel.eval("SwapBlendShape")
out_h = [n for n in cmds.listHistory(b) if cmds.nodeType(n) == "blendShape"]
