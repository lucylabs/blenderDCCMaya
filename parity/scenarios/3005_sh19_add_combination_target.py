"""Shape Editor > Create > Add Combination Target (AddCombinationTarget: performCombinationTargetAdd 0) with targets t0 and t1 picked (bs.t0, bs.t1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add Combination Target'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
ts = []
for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
    t = cmds.duplicate(base, n="t%d" % i)[0]
    cmds.move(x, y, 0, t + ".vtx[%d]" % (3 + i), r=True)
    ts.append(t)
bs = cmds.blendShape(ts, base, n="bs")[0]
cmds.select(bs + ".t0", bs + ".t1")
mel.eval("AddCombinationTarget")
out_alias = cmds.aliasAttr(bs, q=True)
cmds.setAttr(bs + ".w[0]", 1)
cmds.setAttr(bs + ".w[1]", 1)
out_wlast = [round(cmds.getAttr(bs + ".w[%d]" % i), 4) for i in cmds.getAttr(bs + ".weight", multiIndices=True)]
