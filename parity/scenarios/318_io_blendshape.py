"""File interop: a plane with a blend shape target (middle vertices raised), weight 0.5."""
PARITY = {'import': ['fbx'], 'reexport': ['fbx'], 'skip': ['uvs'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="base")[0]
tgt = cmds.duplicate(base, n="raised")[0]
cmds.move(0, 1, 0, tgt + ".vtx[4]", relative=True)
bs = cmds.blendShape(tgt, base, n="faceBS")[0]
cmds.delete(tgt)
cmds.setAttr(bs + ".raised", 0.5)
cmds.select(clear=True)
