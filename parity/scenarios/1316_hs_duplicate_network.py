"""Hypershade > Edit > Duplicate > Shading Network (duplicate -upstreamNodes) of a blinn with a checker."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Edit/Duplicate/Shading Network']}

import maya.cmds as cmds

m = cmds.shadingNode("blinn", asShader=True)
t = cmds.shadingNode("checker", asTexture=True)
cmds.connectAttr(t + ".outColor", m + ".color")
out_dup = cmds.duplicate(m, upstreamNodes=True)
out_up = cmds.listConnections(out_dup[0] + ".color")
out_mats = sorted(cmds.ls(materials=True))
