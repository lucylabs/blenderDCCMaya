"""Skin > Copy Skin Weights (copySkinWeights -noMirror, closest point, one to one) between two bound planes."""
PARITY = {"issues": [460, 462], "tol": {}, "dump": ["skin"]}

import maya.cmds as cmds

src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="src")[0]
dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="dst")[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 2))
j2 = cmds.joint(p=(0, 0, 0))
j3 = cmds.joint(p=(0, 0, -2))
sc1 = cmds.skinCluster(j1, j2, j3, src, toSelectedBones=True)[0]
sc2 = cmds.skinCluster(j1, j2, j3, dst, toSelectedBones=True)[0]
cmds.skinPercent(sc1, src + ".vtx[0:4]", transformValue=[(j3, 1.0)])
cmds.copySkinWeights(sourceSkin=sc1, destinationSkin=sc2, noMirror=True, surfaceAssociation="closestPoint",
                     influenceAssociation="oneToOne")
out_w0 = cmds.skinPercent(sc2, dst + ".vtx[0]", q=True, value=True)
