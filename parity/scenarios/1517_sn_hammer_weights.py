"""Skin > Hammer Skin Weights (WeightHammer) on one middle vertex with odd weights."""
PARITY = {'tol': {'out': 0.01}, 'skip': ['uvs'], 'menu': ['Skin/Hammer Skin Weights'], 'dump': ['skin']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 0), n="j2")
m = cmds.polyCylinder(n="tube", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, m)
sc = cmds.skinCluster(j1, j2, m, tsb=True)[0]
cmds.skinPercent(sc, m + ".vtx[13]", transformValue=[(j1, 0.95), (j2, 0.05)])
cmds.select(m + ".vtx[13]")
mel.eval("WeightHammer")
out_w = [round(v, 4) for v in cmds.skinPercent(sc, m + ".vtx[13]", q=True, value=True)]
