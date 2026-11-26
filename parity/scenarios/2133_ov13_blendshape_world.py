"""Deform > Blend Shape (blendShape -origin world) with a moved target at weight 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Blend Shape'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="tgt")[0]
cmds.move(3, 0, 0, t)
cmds.move(0, 0.5, 0, t + ".vtx[2:3]", r=True)
bs = cmds.blendShape(t, base, origin="world", n="bs1")[0]
cmds.setAttr(bs + ".weight[0]", 1)
