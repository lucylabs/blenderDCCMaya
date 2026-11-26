"""Shape Editor > Shapes > Mirror Target (blendShape -mirrorTarget, +X to -X, object space), weight 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Mirror Target'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.blendShape(bs, e=True, mirrorTarget=[(0, 0)], mirrorDirection=0, symmetryAxis="x", symmetrySpace=1)
cmds.setAttr(bs + ".weight[0]", 1)
