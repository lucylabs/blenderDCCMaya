"""UV > Delete UVs (polyMapDel) on one face of a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Delete UVs']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyMapDel(c + ".f[0]")
out_uv = cmds.polyEvaluate(c, uvcoord=True)
