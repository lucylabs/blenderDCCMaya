"""UV Editor > Select > Filter Selection > Contained Faces (ConvertSelectionToContainedFaces) from a vertex set."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Select/Filter Selection/Contained Faces']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.select(c + ".vtx[0:2]", c + ".vtx[4:6]", c + ".vtx[8:10]")
mel.eval("ConvertSelectionToContainedFaces")
out_sel = cmds.ls(sl=True, flatten=True)
