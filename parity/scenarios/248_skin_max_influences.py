"""Bind Skin with Max Influences 2 (skinCluster -mi 2 -omi) on a 6-span cylinder to a 4-joint chain."""
PARITY = {"issues": [164, 94], "tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

cyl = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6)[0]
cmds.move(0, 3, 0, cyl)
cmds.select(clear=True)
joints = [cmds.joint(p=(0, y, 0)) for y in (0, 2, 4, 6)]
sc = cmds.skinCluster(joints, cyl, toSelectedBones=True, maximumInfluences=2, obeyMaxInfluences=True)[0]
out_mi = cmds.skinCluster(sc, q=True, maximumInfluences=True)
cmds.rotate(0, 0, 30, joints[1])
