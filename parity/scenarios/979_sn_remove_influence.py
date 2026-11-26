"""Skin > Edit Influences > Remove Influence (skinCluster -removeInfluence j3)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'dump': ['skin'], 'menu': ['Skin/Edit Influences/Remove Influence']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 0), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, m)
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
cmds.skinCluster(sc, edit=True, removeInfluence=j3)
out_inf = cmds.skinCluster(sc, q=True, influence=True)
out_w = cmds.skinPercent(sc, m + ".vtx[20]", q=True, value=True)
