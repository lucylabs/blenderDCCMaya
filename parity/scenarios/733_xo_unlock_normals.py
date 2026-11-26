"""Set normal (polyNormalPerVertex -xyz 0 1 0) on vertex 2 then Unlock Normals (-ufn 1): back to face normals."""
PARITY = {"issues": [342], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyNormalPerVertex(m + '.vtx[2]', xyz=(0, 1, 0))
out_locked = cmds.polyNormalPerVertex(m + '.vtx[2]', q=True, fn=True)
cmds.polyNormalPerVertex(m + '.vtx[2]', ufn=True)
out_unlocked = cmds.polyNormalPerVertex(m + '.vtx[2]', q=True, fn=True)
