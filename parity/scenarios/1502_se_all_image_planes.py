"""Select > All by Type > Image Planes (SelectAllImagePlanes) with a free image plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Image Planes']}

import maya.cmds as cmds
import maya.mel as mel

ip = cmds.imagePlane()
cmds.polyCube(n="box")
mel.eval("SelectAllImagePlanes")
out_sel = cmds.ls(sl=True)
