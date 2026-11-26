"""Select > Convert Selection > To Edge Ring (SelectEdgeRingSp) from grid.e[16]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Edge Ring']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".e[16]")
mel.eval("SelectEdgeRingSp")
out_sel = cmds.ls(sl=True, flatten=True)
