"""Mesh > Retopologize (polyRetopo, targetFaceCount 200) on a sphere: face count within 50% of the target."""
PARITY = {"limit": "Maya's Retopologize solver is not public; the kit runs Blender's QuadriFlow (command_line/cmds_poly_ops3.py _retopo): both land in the scenario's own 100-300 range (Maya 183 faces, kit 203; out_in_range matches) but the exact counts and the field-aligned vertex positions (bbox) are each solver's own", "tol": {"pos": 0.1}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

s = cmds.polySphere(r=1, sx=20, sy=20, n="s")[0]
out_node = cmds.polyRetopo(s, targetFaceCount=200, ch=1)
n = cmds.polyEvaluate(s, face=True)
out_in_range = 100 <= n <= 300
out_bbox = cmds.exactWorldBoundingBox(s)
