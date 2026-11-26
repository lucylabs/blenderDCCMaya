"""Shape Editor > Create > Add In-Between Target (blendShape -inBetween at 0.5) of target 0, weight 0.5."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add In-Between Target'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="tgt")[0]
cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)
bs = cmds.blendShape(t, base, n="bs1")[0]
ib = cmds.duplicate(base, n="mid")[0]
cmds.move(0.5, 0, 0, ib + ".vtx[2:3]", r=True)
cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, ib, 0.5))
cmds.setAttr(bs + ".weight[0]", 0.5)
out_p = cmds.pointPosition(base + ".vtx[2]")
