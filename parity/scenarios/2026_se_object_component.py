"""Select > Object/Component (SelectToggleMode) on a selected cube, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Object/Component']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
mel.eval("SelectToggleMode")
out_c = cmds.selectMode(q=True, component=True)
mel.eval("SelectToggleMode")
out_o = cmds.selectMode(q=True, object=True)
cmds.selectMode(object=True)
