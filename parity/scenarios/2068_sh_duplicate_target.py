"""Shape Editor > Shapes > Duplicate Target (blendShape -duplicateTarget) of target 0."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Duplicate Target'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="tgt")[0]
cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)
bs = cmds.blendShape(t, base, n="bs1")[0]
mel.eval("blendShapeDuplicateTarget %s 0" % bs)
out_alias = cmds.aliasAttr(bs, q=True)
out_idx = cmds.getAttr(bs + ".weight", multiIndices=True)
