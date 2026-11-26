"""Edit > Delete All by Type > Lights (DeleteAllLights)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Lights']}

import maya.cmds as cmds
import maya.mel as mel

cmds.pointLight(n="lampA")
cmds.directionalLight(n="sunB")
cmds.polyCube(n="box")
mel.eval("DeleteAllLights")
out_left = sorted(cmds.ls(dag=True, transforms=True))
