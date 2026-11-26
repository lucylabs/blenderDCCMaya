"""Select > Convert Selection > To Faces (ConvertSelectionToFaces) from grid.vtx[6]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To Faces']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".vtx[6]")
mel.eval("ConvertSelectionToFaces")
out_sel = cmds.ls(sl=True, flatten=True)
