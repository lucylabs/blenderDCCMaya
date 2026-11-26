"""UV Editor > Select > Convert Selection > To Connected Faces (polySelect -extendToShell) of one face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Convert Selection/To Connected Faces']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=2, sy=2)[0]
cmds.polyCube(n="box")
cmds.select(clear=True)
cmds.polySelect(g, extendToShell=1)
out_sel = cmds.ls(sl=True, flatten=True)
