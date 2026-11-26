"""Mesh Display > Harden Edge on a sphere (polySoftEdge -a 0): per face-corner vertex normals."""
PARITY = {"issues": [342], "tol": {}, "skip": ["uvs", "edge_ids"], "dump": ["normals"]}  # sphere edge ids: see 02

import maya.cmds as cmds

ball = cmds.polySphere(sx=8, sy=6)[0]
out_node = cmds.polySoftEdge(ball, angle=0, ch=1)
