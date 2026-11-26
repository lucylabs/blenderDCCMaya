"""Deform > Blend Shape > Remove (blendShape -e -rm) the second of two targets."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Blend Shape/Remove'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
t1 = cmds.duplicate(base, n="t1")[0]
cmds.move(0, 0.5, 0, t1 + ".vtx[2:3]", r=True)
t2 = cmds.duplicate(base, n="t2")[0]
cmds.move(0.5, 0, 0, t2 + ".vtx[1]", t2 + ".vtx[3]", r=True)
cmds.move(3, 0, 0, t1)
cmds.move(6, 0, 0, t2)
bs = cmds.blendShape(t1, base, n="bs")[0]
cmds.blendShape(bs, e=True, t=(base, 1, t2, 1.0))
cmds.setAttr(bs + ".weight[0]", 1)
cmds.blendShape(bs, e=True, rm=True, t=(base, 1, t2, 1.0))
out_targets = cmds.blendShape(bs, q=True, t=True)
