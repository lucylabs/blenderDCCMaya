"""blendShape with an in-between at 0.5 (blendShape -e -ib): blended vertex at weights 0.25 / 0.5 / 0.75."""
PARITY = {"issues": [137], "tol": {}, "skip": ["uvs"], "dump": ["blendshape"]}

import maya.cmds as cmds

base = cmds.polyCube(n="base")[0]
full = cmds.polyCube(n="full")[0]
mid = cmds.polyCube(n="mid")[0]
cmds.move(0, 2, 0, full + ".vtx[2]", r=True)
cmds.move(1, 0.5, 0, mid + ".vtx[2]", r=True)
bs = cmds.blendShape(full, base, n="bs")[0]
cmds.blendShape(bs, e=True, inBetween=True, target=(base, 0, mid, 0.5))
out_pts = []
for w in (0.25, 0.5, 0.75):
    cmds.setAttr(bs + ".full", w)
    out_pts.append(cmds.pointPosition(base + ".vtx[2]", world=True))
