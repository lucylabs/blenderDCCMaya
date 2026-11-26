"""Select > All by Type > Brushes (SelectAllBrushes) with two Paint Effects brush nodes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Brushes']}

import maya.cmds as cmds
import maya.mel as mel

b1 = cmds.createNode("brush")
b2 = cmds.createNode("brush")
cmds.select(clear=True)
mel.eval("SelectAllBrushes")
out_sel = sorted(cmds.ls(sl=True))
