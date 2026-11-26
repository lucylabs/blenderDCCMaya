"""Select > CV Selection Boundary (nurbsSelect -borderSelection) on a NURBS plane's CV block."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/CV Selection Boundary']}

import maya.cmds as cmds
import maya.mel as mel

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), u=4, v=4)[0]
cmds.select(srf + ".cv[1:5][1:5]")
mel.eval("SelectCVSelectionBoundary")
out_sel = cmds.ls(sl=True, flatten=True)
