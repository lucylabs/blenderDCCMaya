"""UV > Move and Sew (polyMapSewMove) on a cube edge that is a UV border (e[10], back bottom left)."""
PARITY = {"issues": [483, 484], "tol": {}}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyMapSewMove(cube + ".e[10]", ch=1)
out_uvs = cmds.polyEvaluate(cube, uvcoord=True)
