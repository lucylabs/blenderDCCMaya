"""Create > Type curves (textCurves -t Hi, default font): the number of curve shapes and the top node name."""
PARITY = {"issues": [258], "tol": {"pos": 1e-2, "matrix": 1e-2},
          "accepted": "Glyph advance within 1e-2: both lay the text out in ems (the kit converts Blender's font-bbox "
                      "units, 1479/2631 = 0.5621, to ems), but Maya's 'i' sits at 0.71318 where Liberation Serif (this "
                      "system's Times New Roman, metric-compatible) advances 'H' by 1479/2048 = 0.72217 em; no installed "
                      "font gives Maya's number, so it is Maya's own text engine / font resolution (hinted metrics), "
                      "not a layout rule the kit can copy"}

import maya.cmds as cmds

out_nodes = cmds.textCurves(t="Hi")
out_curve_count = len(cmds.listRelatives(out_nodes[0], allDescendents=True, type="nurbsCurve") or [])
out_char_groups = cmds.listRelatives(out_nodes[0], children=True)
