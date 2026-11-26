"""Bind Skin (skinCluster -tsb, defaults) of a 4-span cylinder to a 2-joint chain, rotate joint2 45 Z: weights and deformed points."""
PARITY = {"issues": [94, 97], "tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=4, sx=8, sy=4)[0]
cmds.move(0, 2, 0, cyl)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 2, 0))
j3 = cmds.joint(p=(0, 4, 0))
out_sc = cmds.skinCluster(j1, j2, j3, cyl, toSelectedBones=True)
cmds.rotate(0, 0, 45, j2)
out_w0 = cmds.skinPercent(out_sc[0], cyl + ".vtx[0]", q=True, value=True)
out_w_mid = cmds.skinPercent(out_sc[0], cyl + ".vtx[16]", q=True, value=True)
