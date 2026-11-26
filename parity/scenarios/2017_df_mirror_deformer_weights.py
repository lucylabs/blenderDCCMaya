"""Deform > Mirror Deformer Weights (copyDeformerWeights -mirrorMode YZ) of a cluster painted on -X."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Mirror Deformer Weights']}

import maya.cmds as cmds

b = cmds.polyPlane(w=4, h=4, sx=4, sy=1, n="pl")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cl, hd = cmds.cluster(b, n="cl1")
cmds.percent(cl, b + ".vtx[0:2]", b + ".vtx[5:7]", v=0.0)
cmds.percent(cl, b + ".vtx[0]", b + ".vtx[5]", v=0.25)
cmds.copyDeformerWeights(ss=shp, ds=shp, sd=cl, dd=cl, mirrorMode="YZ")
out_w = [round(v, 4) for v in cmds.percent(cl, b + ".vtx[0:9]", q=True, v=True)]
