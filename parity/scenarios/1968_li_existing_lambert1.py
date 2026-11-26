"""Lighting/Shading > Assign Existing Material > lambert1 (hyperShade -assign lambert1) on a cube that had a blinn."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Assign Existing Material/Hypershade/lambert1'], 'dump': ['materials']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("blinn", asShader=True)
cmds.select(b)
cmds.hyperShade(assign=m)
cmds.select(b)
cmds.hyperShade(assign="lambert1")
sg = cmds.listConnections(cmds.listRelatives(b, shapes=True)[0], type="shadingEngine")
out_mat = cmds.listConnections(sg[0] + ".surfaceShader")
