"""Shape Editor > Shapes > Merge Targets (blendShape -e -mergeSource 1 -mergeSource 2 -mergeTarget 1): targets t1 and t2 merged into t1, t2 at weight 0.75 (target meshes deleted; t0 at 0.5, t1 at 0.25)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Merge Targets'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
ts = []
for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
    t = cmds.duplicate(base, n="t%d" % i)[0]
    cmds.move(x, y, 0, t + ".vtx[%d]" % (3 + i), r=True)
    ts.append(t)
bs = cmds.blendShape(ts, base, n="bs")[0]
cmds.delete(ts)
cmds.setAttr(bs + ".w[0]", 0.5)
cmds.setAttr(bs + ".w[1]", 0.25)
cmds.setAttr(bs + ".w[2]", 0.75)
cmds.blendShape(bs, e=True, mergeSource=[1, 2], mergeTarget=1)
def _shape(i):
    for j in range(3):
        cmds.setAttr(bs + ".w[%d]" % j, 1 if j == i else 0)
    return [[round(c, 4) for c in cmds.pointPosition(base + ".vtx[%d]" % v)] for v in (3, 4, 5)]
out_w = [round(cmds.getAttr(bs + ".w[%d]" % j), 4) for j in range(3)]
out_shapes = [_shape(i) for i in range(3)]
for j, w in enumerate(out_w):
    cmds.setAttr(bs + ".w[%d]" % j, w)
out_alias = cmds.aliasAttr(bs, q=True)
