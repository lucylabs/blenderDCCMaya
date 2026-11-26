"""UV Editor > Select > Convert Selection > To Contained Edges (ConvertSelectionToContainedEdges: PolySelectConvert 20) of four cube vertices."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Select/Convert Selection/To Contained Edges']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="a")[0]
cmds.select(a + ".vtx[0:3]")
mel.eval("ConvertSelectionToContainedEdges")
out_sel = cmds.ls(sl=True, flatten=True)
