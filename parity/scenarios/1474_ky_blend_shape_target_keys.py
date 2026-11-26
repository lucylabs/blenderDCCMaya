"""Key > Set Blend Shape Target Weight Keys (KeyBlendShapeTargetsWeight) with the base selected at frame 5."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Set Blend Shape Target Weight Keys'], 'dump': ['blendshape']}

import maya.cmds as cmds
import maya.mel as mel

base = cmds.polyCube(n="base")[0]
tgt = cmds.duplicate(base, n="tgt")[0]
cmds.move(0.5, 0.25, 0, tgt + ".vtx[3]", tgt + ".vtx[5]", r=True)
cmds.move(3, 0, 0, tgt)
bs = cmds.blendShape(tgt, base, n="bs1")[0]
cmds.setAttr(bs + ".weight[0]", 0.4)
cmds.currentTime(5)
cmds.select(base)
mel.eval("KeyBlendShapeTargetsWeight")
out_times = cmds.keyframe(bs, q=True, timeChange=True)
