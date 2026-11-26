"""Select > Select Hard Edges (polySelectConstraint -m 3 -t 0x8000 -sm 1) on a cylinder (caps hard, sides soft)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "accepted": "Hard-edge selection not compared: headless mayapy reports every edge of a fresh polyCylinder hard (24 = 16 rim + 8 side edges); GUI Maya has soft sides, so the kit selects the 16 rim edges (decision 2026-11-24)", "accepted_skip": {"outputs": ["out_sel", "out_n"]}}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=1, n='cyl')[0]
cmds.select(m)
cmds.polySelectConstraint(m=3, t=0x8000, sm=1)
out_sel = cmds.ls(sl=True, fl=True)
out_n = len(out_sel)
cmds.polySelectConstraint(dis=True)
