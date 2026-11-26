"""Lighting/Shading > Assign Favorite Material > OpenPBR Surface (createAndAssignShader openPBRSurface) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Assign Favorite Material/OpenPBR Surface'], 'dump': ['materials']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval('createAndAssignShader openPBRSurface ""')
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_sg = sg
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
out_type = cmds.nodeType(out_mat[0])
