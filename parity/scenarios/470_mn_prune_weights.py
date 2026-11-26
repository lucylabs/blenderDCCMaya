"""Skin > Prune Small Weights (skinPercent -pruneWeights 0.2) on a plane bound to three joints."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=1, sx=8, sy=1, n="p")[0]
cmds.select(clear=True)
js = [cmds.joint(p=(x, 0, 0)) for x in (-2, 0, 2)]
sc = cmds.skinCluster(js, p, toSelectedBones=True, maximumInfluences=3, dropoffRate=4)[0]
cmds.skinPercent(sc, p + ".vtx[*]", pruneWeights=0.2)
out_w = [cmds.skinPercent(sc, "%s.vtx[%d]" % (p, i), q=True, value=True) for i in (0, 2, 3, 4)]
