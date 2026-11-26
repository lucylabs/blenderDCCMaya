"""blendShape weight keyed 0 at frame 1 and 1 at frame 10; time 5: weight and blended points."""
PARITY = {"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
target = cmds.polyCube(n="smile")[0]
cmds.scale(1, 2, 1, target + ".vtx[2:5]", r=True)
bs = cmds.blendShape(target, base, n="faceShapes")[0]
cmds.setKeyframe(bs, attribute="smile", t=1, v=0)
cmds.setKeyframe(bs, attribute="smile", t=10, v=1)
cmds.currentTime(5)
out_w5 = cmds.getAttr(bs + ".smile")
