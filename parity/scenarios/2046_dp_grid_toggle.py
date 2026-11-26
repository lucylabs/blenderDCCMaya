"""Display > Grid (grid -toggle 0, then 1): the grid visibility."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Grid']}

import maya.cmds as cmds

cmds.grid(toggle=False)
out_off = cmds.grid(q=True, toggle=True)
cmds.grid(toggle=True)
out_on = cmds.grid(q=True, toggle=True)
