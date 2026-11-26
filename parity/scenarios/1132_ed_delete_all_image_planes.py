"""Edit > Delete All by Type > Image Planes (DeleteAllImagePlanes) with two free image planes and a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Image Planes']}

import maya.cmds as cmds
import maya.mel as mel

cmds.polyCube(n="box")
cmds.imagePlane()
cmds.imagePlane()
mel.eval("DeleteAllImagePlanes")
out_ip = cmds.ls(type="imagePlane")
