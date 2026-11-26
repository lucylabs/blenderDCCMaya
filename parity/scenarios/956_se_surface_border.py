"""Select > Surface Border on a NURBS plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Surface Border']}

import maya.cmds as cmds
import maya.mel as mel

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), u=2, v=2)[0]
cmds.select(srf)
mel.eval("SelectSurfaceBorder")
out_sel = cmds.ls(sl=True, flatten=True)
