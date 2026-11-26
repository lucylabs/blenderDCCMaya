"""Shape Editor > Create > Add Target (AddTargetShape): a new empty target on the selected base."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Create/Add Target'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.select(base)
mel.eval("AddTargetShape")
out_alias = cmds.aliasAttr(bs, q=True)
