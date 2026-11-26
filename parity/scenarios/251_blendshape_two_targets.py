"""blendShape with two targets raise and shift (weights 0.3 and 0.6, set with blendShape -e -w)."""
PARITY = {"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
t1 = cmds.polyCube(n="raise")[0]
t2 = cmds.polyCube(n="shift")[0]
cmds.move(0, 1, 0, t1 + ".vtx[2:5]", r=True)
cmds.move(1, 0, 0, t2 + ".vtx[1]", t2 + ".vtx[3]", r=True)
bs = cmds.blendShape(t1, t2, base, n="bs")[0]
cmds.blendShape(bs, e=True, weight=[(0, 0.3), (1, 0.6)])
out_w = cmds.blendShape(bs, q=True, weight=True)
out_targets = cmds.blendShape(bs, q=True, target=True)
