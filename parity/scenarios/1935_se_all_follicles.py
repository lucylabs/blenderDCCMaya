"""Select > All by Type > Follicles (SelectAllFollicles) with two follicles."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Follicles']}

import maya.cmds as cmds
import maya.mel as mel

f1 = cmds.createNode("follicle")
f2 = cmds.createNode("follicle")
cmds.select(clear=True)
mel.eval("SelectAllFollicles")
out_sel = sorted(cmds.ls(sl=True))
