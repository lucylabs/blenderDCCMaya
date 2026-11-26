"""Display > Object Display > Ignore Hardware Shader (the shape's ignoreHwShader 1) on a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Object Display/Ignore Hardware Shader']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.setAttr(shp + ".ignoreHwShader", 1)
out_v = cmds.getAttr(shp + ".ignoreHwShader")
