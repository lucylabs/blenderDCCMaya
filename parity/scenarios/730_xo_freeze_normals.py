"""Modify > Freeze Transformations with Normals (makeIdentity -a 1 -t 1 -r 1 -s 1 -n 1) of a rotated, non-uniformly scaled cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.rotate(30, 20, 0, m)
cmds.scale(2, 1, 0.5, m)
cmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=1)
out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0]', q=True, freezeNormal=True)
