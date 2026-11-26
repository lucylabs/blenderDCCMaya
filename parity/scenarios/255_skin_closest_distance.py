"""Bind Skin by Closest Distance (skinCluster -bm 0, defaults) of a 4x1 plane to a bent 3-joint chain."""
PARITY = {"issues": [164], "tol": {}, "dump": ["skin"]}

import maya.cmds as cmds

plane = cmds.polyPlane(w=4, h=1, sx=4, sy=1)[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(-2, 0, 0))
j2 = cmds.joint(p=(0, 0, 0))
j3 = cmds.joint(p=(2, 0, 0))
cmds.skinCluster(j1, j2, j3, plane, toSelectedBones=True, bindMethod=0)
cmds.rotate(0, 30, 0, j2)
