"""Select > Convert Selection > To Contained Faces (ConvertSelectionToContainedFaces) from grid.vtx[5:6]", g + ".vtx[10:11]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Contained Faces']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".vtx[5:6]", g + ".vtx[10:11]")
mel.eval("ConvertSelectionToContainedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
