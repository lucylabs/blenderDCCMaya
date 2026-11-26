"""Skin > Copy / Paste Vertex Weights (CopyVertexWeights / PasteVertexWeights) from a top vertex to a bottom one."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skin/Copy Vertex Weights', 'Skin/Paste Vertex Weights'], 'dump': ['skin']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 0), n="j2")
m = cmds.polyCylinder(n="tube", sx=6, sy=4, h=8)[0]
cmds.move(0, 4, 0, m)
sc = cmds.skinCluster(j1, j2, m, tsb=True)[0]
cmds.select(m + ".vtx[24]")
mel.eval("CopyVertexWeights")
cmds.select(m + ".vtx[0]")
mel.eval("PasteVertexWeights")
out_w = cmds.skinPercent(sc, m + ".vtx[0]", q=True, value=True)
