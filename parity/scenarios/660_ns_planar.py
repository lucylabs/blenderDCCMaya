"""Surfaces > Planar (planarSrf) of a closed linear square curve: a trimmed planar surface."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

sq = cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0), (4, 0, 4), (0, 0, 4), (0, 0, 0)], n='sq')
out_nodes = cmds.planarSrf(sq, ch=True, d=3, ko=False, tol=0.01, rn=False, po=0)
out_type = cmds.nodeType(cmds.listRelatives(out_nodes[0], s=True)[0])
