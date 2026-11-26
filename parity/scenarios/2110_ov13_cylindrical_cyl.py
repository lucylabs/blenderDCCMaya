"""UV > Cylindrical (polyCylindricalProjection) on a cylinder."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV/Cylindrical']}

import maya.cmds as cmds

c = cmds.polyCylinder(sx=8, n="cyl")[0]
cmds.polyCylindricalProjection(c + ".f[0:7]")
out_n = cmds.polyEvaluate(c, uv=True)
