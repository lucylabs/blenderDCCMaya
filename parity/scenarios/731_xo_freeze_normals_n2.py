"""makeIdentity -a 1 -n 2 (freeze normals only for non-rigid) of a uniformly scaled, rotated cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.rotate(0, 45, 0, m)
cmds.scale(2, 2, 2, m)
cmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=2)
out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0]', q=True, freezeNormal=True)
