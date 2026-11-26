"""Lighting/Shading > Assign Existing Material > standardSurface1 (hyperShade -assign standardSurface1) on a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Assign Existing Material/Hypershade/standardSurface1'], 'dump': ['materials']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.select(b)
cmds.hyperShade(assign="standardSurface1")
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
