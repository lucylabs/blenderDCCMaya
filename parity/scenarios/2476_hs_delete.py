"""Hypershade > Edit > Delete (delete the selected material)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete']}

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
cmds.select(m)
cmds.delete()
out_mat = sorted(cmds.ls(materials=True))
out_tex = sorted(cmds.ls(textures=True))
out_util = sorted(n for n in cmds.ls(type=["multiplyDivide", "reverse", "place2dTexture"]))
