"""Skin > Smooth Skin Weights (default options) on all vertices of a bound cylinder."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'dump': ['skin'], 'menu': ['Skin/Smooth Skin Weights']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 0), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
m = cmds.polyCylinder(n="limb", r=0.5, h=4, sx=6, sy=4)[0]
cmds.move(0, 2, 0, m)
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, n="skin")[0]
cmds.select(m + ".vtx[*]")
mel.eval("SmoothSkinWeights")
out_w = cmds.skinPercent(sc, m + ".vtx[12]", q=True, value=True)
