"""Mesh Tools > Circularize on the 4 middle faces of a 4x4 plane (polyCircularize defaults)."""
PARITY = {"issues": [465, 321], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=4, sy=4, w=4, h=4)[0]
out_node = cmds.polyCircularize(plane + ".f[5:6]", plane + ".f[9:10]", ch=1)
