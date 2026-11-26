"""UV Editor > Modify > Orient Shells to Edges (texOrientEdge) on one edge of a rotated plane."""
PARITY = {'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Orient Shells to Edges']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=1, sy=1)[0]
cmds.polyEditUV(c + ".map[*]", pivotU=0.5, pivotV=0.5, angle=20)
cmds.select(c + ".e[0]")
mel.eval("texOrientEdge")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
