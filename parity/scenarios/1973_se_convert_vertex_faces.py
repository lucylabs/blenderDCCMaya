"""Select > Convert Selection > To Vertex Faces (ConvertSelectionToVertexFaces: PolySelectConvert 5) of a cube vertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Convert Selection/To Vertex Faces']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="a")[0]
cmds.select(a + ".vtx[0]", a + ".vtx[7]")
mel.eval("ConvertSelectionToVertexFaces")
out_sel = cmds.ls(sl=True, flatten=True)
