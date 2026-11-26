"""Shape Editor > Shapes > Key: the target weight keyed at frames 1 (0) and 10 (1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Key'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.setKeyframe(bs, attribute="tgt", t=1, v=0)
cmds.setKeyframe(bs, attribute="tgt", t=10, v=1)
out_w5 = cmds.getAttr(bs + ".tgt", time=5)
out_times = cmds.keyframe(bs, attribute="tgt", q=True, timeChange=True)
