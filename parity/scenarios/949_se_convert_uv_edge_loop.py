"""Select > Convert Selection > To UV Edge Loop (ConvertSelectionToUVEdgeLoop) from grid.e[16]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To UV Edge Loop']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[16]")
mel.eval("ConvertSelectionToUVEdgeLoop")
out_sel = cmds.ls(sl=True, flatten=True)
