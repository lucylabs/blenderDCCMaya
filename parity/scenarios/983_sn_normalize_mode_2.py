"""Skin > Normalize Weights > Enable Weight Post Normalization (skinCluster.normalizeWeights = 2)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Normalize Weights/Enable Weight Post Normalization']}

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
out_mode = cmds.getAttr(sc + ".normalizeWeights")
