"""Skin > Bind Skin (skinCluster -toSelectedBones -maximumInfluences 2 -obeyMaxInfluences -dropoffRate 6)."""
PARITY = {'tol': {'weight': 0.001, 'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Bind Skin'], 'dump': ['skin']}

import maya.cmds as cmds

m = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6, n="arm")[0]
cmds.move(0, 3, 0, m)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True, maximumInfluences=2, obeyMaxInfluences=True, dropoffRate=6)[0]
cmds.rotate(0, 0, 40, j2)
