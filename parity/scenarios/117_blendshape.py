"""blendShape: a target cube with a moved vertex, weight 0.5: weights and the blended points."""
PARITY = {"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
target = cmds.polyCube(n="target")[0]
cmds.move(0, 1, 0, target + ".vtx[3]", r=True)
cmds.move(3, 0, 0, target)
out_bs = cmds.blendShape(target, base)
cmds.setAttr(out_bs[0] + ".target", 0.5)
out_w = cmds.blendShape(out_bs[0], q=True, weight=True)
