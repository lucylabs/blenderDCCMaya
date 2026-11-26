"""UV Editor > Select > Inverse (select -tgl <mesh>.map[*]) of three picked UVs."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Inverse']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
cmds.select(p + ".map[0:2]")
cmds.select(p + ".map[*]", toggle=True)
out_sel = cmds.ls(sl=True, flatten=True)
