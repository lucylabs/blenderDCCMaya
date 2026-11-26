"""Select > All by Type > Sculpt Objects (SelectAllSculptObjects) after a sculpt deformer on a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Sculpt Objects']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
sc = cmds.sculpt(b)
cmds.select(clear=True)
mel.eval("SelectAllSculptObjects")
out_sel = sorted(cmds.ls(sl=True))
