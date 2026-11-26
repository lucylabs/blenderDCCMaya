"""Surfaces > Extrude (extrude, Tube, at path, component pivot) of a circle along a curved path."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

prof = cmds.circle(nr=(0, 1, 0), r=0.5, n='prof')[0]
path = cmds.curve(d=3, p=[(0, 0, 0), (0, 3, 0), (3, 6, 0), (6, 6, 0)], n='path')
out_nodes = cmds.extrude(prof, path, ch=True, rn=False, po=0, et=2, ucp=1, fpt=1, upn=1, rotation=0, scale=1, rsp=1)
