"""Toon > Assign Fill Shader > Shaded Brightness Three Tone (AssignToonShaderThreeToneBrightness) on a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Assign Fill Shader/Shaded Brightness Three Tone'], 'dump': ['materials']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("AssignToonShaderThreeToneBrightness")
sg = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0], type="shadingEngine")
out_sg = sg
m = cmds.listConnections(sg[0] + ".surfaceShader")
out_m = m
out_type = cmds.nodeType(m[0])
