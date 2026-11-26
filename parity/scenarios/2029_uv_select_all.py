"""UV Editor > Select > All (select -r <mesh>.map[*]) after picking three UVs."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/All']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
cmds.select(p + ".map[0:2]")
cmds.select(p + ".map[*]")
out_sel = len(cmds.ls(sl=True, flatten=True))
