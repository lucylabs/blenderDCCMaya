"""Shape Editor > Shapes > Set as Combination Target (combinationShape): target 3 driven by targets 1 and 2."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Set as Combination Target'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
ts = []
for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
    t = cmds.duplicate(base, n="t%d" % i)[0]
    cmds.move(x, y, 0, t + ".vtx[3]", r=True)
    cmds.move(3 * (i + 1), 0, 0, t)
    ts.append(t)
bs = cmds.blendShape(ts, base, n="bs")[0]
out_cs = cmds.combinationShape(blendShape=bs, combinationTargetIndex=2, driverTargetIndex=[0, 1])
cmds.setAttr(bs + ".weight[0]", 1)
cmds.setAttr(bs + ".weight[1]", 0.5)
out_w2 = cmds.getAttr(bs + ".weight[2]")
