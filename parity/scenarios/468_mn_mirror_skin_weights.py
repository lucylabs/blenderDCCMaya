"""Skin > Mirror Skin Weights (copySkinWeights -mirrorMode YZ, closest point / closest joint) after the +X half was
painted onto the right joint."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=1, sx=4, sy=1, n="p")[0]
cmds.select(clear=True)
root = cmds.joint(p=(0, 0, 0), n="root")
cmds.select(clear=True)
cmds.select(root)
r = cmds.joint(p=(2, 0, 0), n="R_tip")
cmds.select(root)
l = cmds.joint(p=(-2, 0, 0), n="L_tip")
sc = cmds.skinCluster(root, r, l, p, toSelectedBones=True)[0]
right = [v for v in cmds.ls(p + ".vtx[*]", flatten=True) if cmds.pointPosition(v, world=True)[0] > 0.5]
cmds.skinPercent(sc, right, transformValue=[(r, 1.0)])
cmds.copySkinWeights(ss=sc, ds=sc, mirrorMode="YZ", mirrorInverse=True, surfaceAssociation="closestPoint",
                     influenceAssociation="closestJoint")
out_w = cmds.skinPercent(sc, p + ".vtx[0]", q=True, value=True)
