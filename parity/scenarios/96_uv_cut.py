"""UV > Cut (polyMapCut) on the cube's front top edge: UV count and per-corner UVs."""
PARITY = {"issues": [], "tol": {"uv": 3e-4, "out": 3e-4}, "accepted": "Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)"}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyMapCut(cube + ".e[1]", ch=1)
out_uvs = cmds.polyEvaluate(cube, uvcoord=True)
