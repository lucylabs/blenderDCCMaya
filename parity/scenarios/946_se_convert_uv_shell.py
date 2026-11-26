"""Select > Convert Selection > To UV Shell (ConvertSelectionToUVShell) from grid.map[6]."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Select/Convert Selection/To UV Shell']}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".map[6]")
mel.eval("ConvertSelectionToUVShell")
out_sel = cmds.ls(sl=True, flatten=True)
