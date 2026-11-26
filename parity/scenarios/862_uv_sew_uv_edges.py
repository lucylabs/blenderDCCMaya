"""UV > Sew UV Edges (polyMapSew) on a cut inner edge of a plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Sew UV Edges']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.polyMapCut(g + ".e[12]")
n0 = cmds.polyEvaluate(g, uvcoord=True)
out_node = cmds.polyMapSew(g + ".e[12]")
out_uv = [n0, cmds.polyEvaluate(g, uvcoord=True)]
