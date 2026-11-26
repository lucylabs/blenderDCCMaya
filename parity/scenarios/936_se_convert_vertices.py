"""Select > Convert Selection > To Vertices (ConvertSelectionToVertices) from grid.f[5]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Vertices']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".f[5]")
mel.eval("ConvertSelectionToVertices")
out_sel = cmds.ls(sl=True, flatten=True)
