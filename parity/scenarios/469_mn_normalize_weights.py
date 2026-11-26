"""Skin > Normalize Weights: normalization off, two influences set to 0.6 / 0.6, then
skinCluster -e -forceNormalizeWeights."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=1, sy=1, n="p")[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 1))
j2 = cmds.joint(p=(0, 0, -1))
sc = cmds.skinCluster(j1, j2, p, toSelectedBones=True)[0]
cmds.setAttr(sc + ".normalizeWeights", 0)
cmds.skinPercent(sc, p + ".vtx[0]", transformValue=[(j1, 0.6), (j2, 0.6)], normalize=False)
out_before = cmds.skinPercent(sc, p + ".vtx[0]", q=True, value=True)
cmds.setAttr(sc + ".normalizeWeights", 1)
cmds.skinCluster(sc, e=True, forceNormalizeWeights=True)
out_after = cmds.skinPercent(sc, p + ".vtx[0]", q=True, value=True)
