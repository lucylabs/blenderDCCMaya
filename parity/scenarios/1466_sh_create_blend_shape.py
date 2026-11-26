"""Shape Editor > Create > Blend Shape Deformer (CreateBlendShape): target then base selected, weight 1."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Blend Shape Deformer'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
cmds.select(tgt, base)
mel.eval("CreateBlendShape")
bs = cmds.ls(type="blendShape")[0]
cmds.setAttr(bs + ".weight[0]", 1)
out_bs = cmds.ls(type="blendShape")
out_alias = cmds.aliasAttr(bs, q=True)
