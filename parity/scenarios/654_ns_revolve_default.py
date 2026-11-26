"""Surfaces > Revolve (revolve, menu defaults: Y axis, 0-360, 8 segments) of a profile curve."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n='profile')
out_nodes = cmds.revolve(prof, ch=True, po=0, rn=False, ssw=0, esw=360, ut=False, tol=0.01, d=3, s=8, ulp=True, ax=(0, 1, 0))
out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]
