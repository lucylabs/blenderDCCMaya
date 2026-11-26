"""Edit > Delete All by Type > Cameras (DeleteAllCameras)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Cameras']}

import maya.cmds as cmds
import maya.mel as mel

cmds.camera()
cmds.camera()
cmds.polyCube(n="box")
mel.eval("DeleteAllCameras")
out_left = sorted(cmds.ls(dag=True, transforms=True))
