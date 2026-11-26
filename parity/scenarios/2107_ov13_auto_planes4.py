"""UV > Automatic (polyAutoProjection -planes 4) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Automatic']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyAutoProjection(b + ".f[0:5]", planes=4)
out_n = cmds.polyEvaluate(b, uv=True)
