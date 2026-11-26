"""Skin > Bind Skin (skinCluster -normalizeWeights 2: post) then one weight set by hand."""
PARITY = {'tol': {'weight': 0.001, 'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Bind Skin'], 'dump': ['skin']}

import maya.cmds as cmds

m = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6, n="arm")[0]
cmds.move(0, 3, 0, m)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, normalizeWeights=2)[0]
cmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(j1, 0.3)], normalize=False)
out_w = cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True)
