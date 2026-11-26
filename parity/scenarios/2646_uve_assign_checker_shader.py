"""UV Editor > Create > Assign Checker Shader (TogglePolyUVsCreateShader) on a selected cube: a checker material assigned."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Create/Assign Checker Shader']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("TogglePolyUVsCreateShader")
out_sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_tex = sorted(cmds.ls(textures=True))
