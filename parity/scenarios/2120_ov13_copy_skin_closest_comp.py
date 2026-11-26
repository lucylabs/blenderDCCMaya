"""Skin > Copy Skin Weights (copySkinWeights -noMirror -surfaceAssociation closestComponent) between two bound cylinders."""
PARITY = {'tol': {'weight': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Copy Skin Weights'], 'dump': ['skin']}

import maya.cmds as cmds

m = cmds.polyCylinder(r=0.5, h=6, sx=6, sy=6, n="arm")[0]
cmds.move(0, 3, 0, m)
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
sc = cmds.skinCluster(j1, j2, j3, m, toSelectedBones=True)[0]
m2 = cmds.duplicate(m, n="arm2")[0]
cmds.delete(m2, ch=True)
sc2 = cmds.skinCluster(j1, j2, j3, m2, toSelectedBones=True, bindMethod=1, maximumInfluences=1)[0]
cmds.copySkinWeights(ss=sc, ds=sc2, noMirror=True, surfaceAssociation="closestComponent", influenceAssociation="oneToOne")
