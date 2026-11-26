"""Maya ASCII: a plane with a blend shape target (middle vertices raised), weight 0.5 (scene of 318_io_blendshape)"""
PARITY = {'skip': ['uvs'], 'dump': ['blendshape'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

base = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="base")[0]
tgt = cmds.duplicate(base, n="raised")[0]
cmds.move(0, 1, 0, tgt + ".vtx[4]", relative=True)
bs = cmds.blendShape(tgt, base, n="faceBS")[0]
cmds.delete(tgt)
cmds.setAttr(bs + ".raised", 0.5)
cmds.select(clear=True)
