"""Select > Convert Selection > To Vertex Perimeter (ConvertSelectionToVertexPerimeter) from grid.f[5:6]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Vertex Perimeter']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".f[5:6]")
mel.eval("ConvertSelectionToVertexPerimeter")
out_sel = cmds.ls(sl=True, flatten=True)
