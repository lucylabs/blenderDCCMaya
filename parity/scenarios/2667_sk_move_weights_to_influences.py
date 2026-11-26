"""Skin > Move Weights to Influences (MoveInfluence): two vertices, j1 (source), then j3 (target)."""
PARITY = {'tol': {'out': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Move Weights to Influences']}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]
cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, -2, 0))
j2 = cmds.joint(n="j2", p=(0, 0, 0))
j3 = cmds.joint(n="j3", p=(0, 2, 0))
sc0 = cmds.skinCluster(j1, m, toSelectedBones=False)[0]
cmds.select(m + ".vtx[10:13]", j1, j3)
mel.eval("MoveInfluence")
sc = cmds.ls(type="skinCluster")
out_sc = sc
out_w = [[round(w, 4) for w in cmds.skinPercent(sc[0], m + ".vtx[%d]" % i, q=True, value=True)] for i in (0, 12, 22)] if sc else None
