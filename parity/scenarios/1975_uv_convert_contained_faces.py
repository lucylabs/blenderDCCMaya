"""UV Editor > Select > Convert Selection > To Contained Faces (ConvertSelectionToContainedFaces: PolySelectConvert 10) of six cube vertices."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Convert Selection/To Contained Faces']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="a")[0]
cmds.select(a + ".vtx[0:5]")
mel.eval("ConvertSelectionToContainedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
