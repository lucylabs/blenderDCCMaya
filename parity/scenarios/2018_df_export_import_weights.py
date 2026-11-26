"""Deform > Export Weights / Import Weights (deformerWeights -export / -im) of a cluster, weights flooded in between."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Export Weights...', 'Deform/Import Weights...']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
b = cmds.polyPlane(w=4, h=4, sx=4, sy=1, n="pl")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cl, hd = cmds.cluster(b, n="cl1")
cmds.percent(cl, b + ".vtx[0:2]", b + ".vtx[5:7]", v=0.0)
cmds.percent(cl, b + ".vtx[0]", b + ".vtx[5]", v=0.25)
cmds.deformerWeights("df13_cl.xml", export=True, deformer=cl, path=D)
cmds.percent(cl, b + ".vtx[0:9]", v=1.0)
cmds.deformerWeights("df13_cl.xml", im=True, deformer=cl, path=D)
out_w = [round(v, 4) for v in cmds.percent(cl, b + ".vtx[0:9]", q=True, v=True)]
