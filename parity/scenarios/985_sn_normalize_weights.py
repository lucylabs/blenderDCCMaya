"""Skin > Normalize Weights > Normalize Weights (skinCluster -forceNormalizeWeights) after post-mode edits."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Normalize Weights/Normalize Weights']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 0), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, m)
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
cmds.setAttr(sc + ".normalizeWeights", 2)
cmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(j1, 2.0)], normalize=False)
cmds.skinCluster(sc, edit=True, forceNormalizeWeights=True)
out_w = cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True)
