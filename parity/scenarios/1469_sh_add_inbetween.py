"""Shape Editor > Create > Add Selection as In-Between Target (blendShape -ib) at weight 0.5."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add Selection as In-Between Target'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
mid = cmds.duplicate(base, n="mid")[0]
cmds.move(0, 0.6, 0, mid + ".vtx[3]", r=True)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, mid, 0.5))
cmds.setAttr(bs + ".weight[0]", 0.5)
out_alias = cmds.aliasAttr(bs, q=True)
