"""Select > Convert Selection > To Contained Edges (ConvertSelectionToContainedEdges) from grid.vtx[6:7]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Contained Edges']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".vtx[6:7]")
mel.eval("ConvertSelectionToContainedEdges")
out_sel = cmds.ls(sl=True, flatten=True)
