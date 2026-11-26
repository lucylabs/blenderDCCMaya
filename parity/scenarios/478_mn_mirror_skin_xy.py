"""Skin > Mirror Skin Weights across XY (mirrorMode XY) on a plane along Z bound to front / back joints."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=1, h=4, sx=1, sy=4, n="p")[0]
cmds.select(clear=True)
root = cmds.joint(p=(0, 0, 0), n="root")
f = cmds.joint(p=(0, 0, 2), n="front")
cmds.select(root)
b = cmds.joint(p=(0, 0, -2), n="back")
sc = cmds.skinCluster(root, f, b, p, toSelectedBones=True)[0]
front = [v for v in cmds.ls(p + ".vtx[*]", flatten=True) if cmds.pointPosition(v, world=True)[2] > 0.5]
cmds.skinPercent(sc, front, transformValue=[(f, 0.8), (root, 0.2)])
cmds.copySkinWeights(ss=sc, ds=sc, mirrorMode="XY", mirrorInverse=False, surfaceAssociation="closestPoint",
                     influenceAssociation="closestJoint")
out_w = cmds.skinPercent(sc, p + ".vtx[0]", q=True, value=True)
