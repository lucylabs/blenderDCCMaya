"""UV Editor > Select > Clear (select -cl) after picking three UVs."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Clear']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
cmds.select(p + ".map[0:2]")
cmds.select(clear=True)
out_sel = cmds.ls(sl=True)
