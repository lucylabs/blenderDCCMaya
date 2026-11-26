"""Select > Convert Selection > To Shell Border (ConvertSelectionToShellBorder) from one face of a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Convert Selection/To Shell Border']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".f[4]")
mel.eval("ConvertSelectionToShellBorder")
out_sel = cmds.ls(sl=True, flatten=True)
