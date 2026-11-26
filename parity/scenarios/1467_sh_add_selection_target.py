"""Shape Editor > Create > Add Selection as Target (AddSelectionAsTargetShape) to an empty blendShape."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add Selection as Target'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(base, n="bs1")[0]
cmds.select(tgt, base)
mel.eval("AddSelectionAsTargetShape")
cmds.setAttr(bs + ".weight[0]", 0.5)
out_alias = cmds.aliasAttr(bs, q=True)
