"""UV > Cut UV Edges (polyMapCut) on two inner edges of a plane: UV count."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Cut UV Edges']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
out_node = cmds.polyMapCut(g + ".e[12]", g + ".e[13]")
out_uv = cmds.polyEvaluate(g, uvcoord=True)
