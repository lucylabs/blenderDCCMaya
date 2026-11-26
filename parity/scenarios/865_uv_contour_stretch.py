"""UV > Contour Stretch (polyContourProjection, defaults) on a 4x4 plane."""
PARITY = {'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV/Contour Stretch']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
out_node = cmds.polyContourProjection(g + ".f[*]")
out_uv = cmds.polyEvaluate(g, uvcoord=True)
