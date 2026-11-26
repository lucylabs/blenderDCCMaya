"""Edit > Delete by Type > Non-Deformer History (bakePartialHistory -prePostDeformers): polySmooth baked, cluster kept."""
PARITY = {"issues": [18, 129], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polySmooth(cube, dv=1)
clu = cmds.cluster(cube + ".vtx[0:3]")
cmds.move(0, 1, 0, clu[1], r=True)
cmds.bakePartialHistory(cube, prePostDeformers=True)
out_types = sorted(set(cmds.nodeType(h) for h in (cmds.listHistory(cube) or [])))
