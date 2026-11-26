"""Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ -mirrorInverse) on a mirrored two-joint rig."""
PARITY = {'tol': {'weight': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Mirror Skin Weights'], 'dump': ['skin']}

import maya.cmds as cmds

m = cmds.polyCube(w=4, h=1, d=1, sx=4, n="bar")[0]
cmds.select(clear=True)
r = cmds.joint(p=(0, 0, 0), n="root")
l = cmds.joint(p=(-2, 0, 0), n="L_j")
cmds.select(r)
rr = cmds.joint(p=(2, 0, 0), n="R_j")
sc = cmds.skinCluster(r, l, rr, m, toSelectedBones=True)[0]
cmds.skinPercent(sc, m + ".vtx[0]", transformValue=[(l, 1.0)])
cmds.copySkinWeights(ss=sc, ds=sc, mirrorMode="YZ", mirrorInverse=True, surfaceAssociation="closestPoint", influenceAssociation="closestJoint")
