"""Shape Editor > Shapes > Rebuild Target (sculptTarget -regenerate) after deleting the target mesh."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/Shapes/Rebuild Target'], 'dump': ['blendshape']}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.delete(tgt)
out_new = cmds.sculptTarget(bs, e=True, regenerate=True, target=0)
out_exists = cmds.objExists("tgt")
