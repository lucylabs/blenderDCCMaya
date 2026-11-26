"""Shape Editor > Shapes > Reset (blendShape -resetTargetDelta) of a blend shape target at weight 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Reset'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="tgt")[0]
cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)
bs = cmds.blendShape(t, base, n="bs1")[0]
cmds.delete(t)
cmds.setAttr(bs + ".weight[0]", 1)
cmds.blendShape(bs, e=True, resetTargetDelta=(0, 0))
out_p = cmds.pointPosition(base + ".vtx[2]")
