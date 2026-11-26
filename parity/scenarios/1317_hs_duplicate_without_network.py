"""Hypershade > Edit > Duplicate > Without Network (duplicate) of a blinn with a checker."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Edit/Duplicate/Without Network']}

import maya.cmds as cmds

m = cmds.shadingNode("blinn", asShader=True)
t = cmds.shadingNode("checker", asTexture=True)
cmds.connectAttr(t + ".outColor", m + ".color")
out_dup = cmds.duplicate(m)
out_up = cmds.listConnections(out_dup[0] + ".color")
out_mats = sorted(cmds.ls(materials=True))
