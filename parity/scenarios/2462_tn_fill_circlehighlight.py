"""Toon > Assign Fill Shader > Circle Highlight (AssignToonShaderCircleHighlight) on a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Assign Fill Shader/Circle Highlight'], 'dump': ['materials']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("AssignToonShaderCircleHighlight")
sg = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0], type="shadingEngine")
out_sg = sg
m = cmds.listConnections(sg[0] + ".surfaceShader")
out_m = m
out_type = cmds.nodeType(m[0])
