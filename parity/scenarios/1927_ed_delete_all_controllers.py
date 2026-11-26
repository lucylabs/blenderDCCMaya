"""Edit > Delete All by Type > Controllers (DeleteAllControllers) after tagging two cubes as controllers."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Controllers']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
cmds.controller(b)
cmds.controller(c)
out_before = len(cmds.ls(type="controller"))
mel.eval("DeleteAllControllers")
out_after = cmds.ls(type="controller")
