"""UV > Merge UVs (polyMergeUV -distance 0.01) after cutting a plane's inner edge."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Merge UVs']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.polyMapCut(g + ".e[12]")
n0 = cmds.polyEvaluate(g, uvcoord=True)
out_node = cmds.polyMergeUV(g + ".map[*]", distance=0.01)
out_uv = [n0, cmds.polyEvaluate(g, uvcoord=True)]
