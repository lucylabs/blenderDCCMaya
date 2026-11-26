"""Select > All by Type > Strokes (SelectAllStrokes) in a scene without strokes: nothing selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Strokes']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("SelectAllStrokes")
out_sel = cmds.ls(sl=True)
