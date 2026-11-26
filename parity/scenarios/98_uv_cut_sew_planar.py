"""Planar map a 2x2 plane, Cut its middle edges, Move and Sew them back."""
PARITY = {"issues": [483, 484, 485], "tol": {"uv": 3e-4, "out": 3e-4}, "accepted": "Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)"}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyMapCut(plane + ".e[3]", plane + ".e[8]", ch=1)
out_cut = cmds.polyEvaluate(plane, uvcoord=True)
cmds.polyMapSewMove(plane + ".e[3]", plane + ".e[8]", ch=1)
out_sewn = cmds.polyEvaluate(plane, uvcoord=True)
