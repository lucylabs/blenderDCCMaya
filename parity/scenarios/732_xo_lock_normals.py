"""Mesh Display > Lock Normals (polyNormalPerVertex -fn 1) on cube vertices 0-3, then move a vertex: locked normals stay."""
PARITY = {"issues": [342], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyNormalPerVertex(m + '.vtx[0:3]', fn=True)
cmds.move(0, 0.5, 0, m + '.vtx[2]', r=True)
out_frozen = cmds.polyNormalPerVertex(m + '.vtx[0:7]', q=True, fn=True)
