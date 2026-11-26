"""Shape Editor > Create > Add Selection as Combination Target (a third target driven by targets 0 and 1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add Selection as Combination Target']}

import maya.cmds as cmds

b = cmds.polyCube(n="base")[0]
t1 = cmds.polyCube(n="t1")[0]
t2 = cmds.polyCube(n="t2")[0]
cmds.move(1, 0, 0, t1 + ".vtx[0]", r=True)
cmds.move(0, 1, 0, t2 + ".vtx[1]", r=True)
bs = cmds.blendShape(t1, t2, b, n="bs")[0]
t3 = cmds.polyCube(n="t3")[0]
cmds.move(0, 0, 1, t3 + ".vtx[2]", r=True)
cmds.blendShape(bs, e=True, t=(b, 2, t3, 1.0))
cmds.combinationShape(blendShape=bs, combinationTargetIndex=2, driverTargetIndex=[0, 1])
out_al = cmds.aliasAttr(bs, q=True)
cmds.setAttr(bs + ".w[0]", 1)
cmds.setAttr(bs + ".w[1]", 1)
out_w2 = cmds.getAttr(bs + ".w[2]")
