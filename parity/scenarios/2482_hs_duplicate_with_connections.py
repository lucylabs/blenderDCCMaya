"""Hypershade > Edit > Duplicate > With Connections to Network (duplicate -inputConnections) of a textured lambert."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Duplicate/With Connections to Network']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("lambert", asShader=True, n="matA")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matASG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(a, e=True, forceElement=sg)
t = cmds.shadingNode("checker", asTexture=True, n="chk")
cmds.connectAttr(t + ".outColor", m + ".color")
u = cmds.shadingNode("multiplyDivide", asUtility=True, n="md")
u2 = cmds.shadingNode("reverse", asUtility=True, n="rev")
d = cmds.duplicate(m, inputConnections=True)[0]
out_d = d
out_in = cmds.listConnections(d + ".color", source=True, destination=False)
out_mat = sorted(cmds.ls(materials=True))
out_tex = sorted(cmds.ls(textures=True))
out_util = sorted(n for n in cmds.ls(type=["multiplyDivide", "reverse", "place2dTexture"]))
