"""UV > Delete UVs (polyMapDel) on the whole plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Delete UVs']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
out_node = cmds.polyMapDel(g + ".f[*]")
out_uv = cmds.polyEvaluate(g, uvcoord=True)
