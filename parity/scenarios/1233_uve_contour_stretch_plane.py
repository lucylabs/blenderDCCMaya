"""UV Editor > Create > Contour Stretch (polyContourProjection) on a 4x4 plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Contour Stretch']}

import maya.cmds as cmds

p = cmds.polyPlane(n="sheet", sx=4, sy=4)[0]
cmds.move(0, 0.5, 0, p + ".vtx[12]", r=True)
out_node = cmds.polyContourProjection(p + ".f[*]")
