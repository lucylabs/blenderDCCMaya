"""Hypershade > Edit > Delete All by Type > Utilities (HypershadeDeleteAllUtilities)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete All by Type/Utilities']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("lambert", asShader=True, n="matA")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matASG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
cmds.sets(a, e=True, forceElement=sg)
t = cmds.shadingNode("checker", asTexture=True, n="chk")
cmds.connectAttr(t + ".outColor", m + ".color")
u = cmds.shadingNode("multiplyDivide", asUtility=True, n="md")
u2 = cmds.shadingNode("reverse", asUtility=True, n="rev")
mel.eval("HypershadeDeleteAllUtilities")
out_mat = sorted(cmds.ls(materials=True))
out_tex = sorted(cmds.ls(textures=True))
out_util = sorted(n for n in cmds.ls(type=["multiplyDivide", "reverse", "place2dTexture"]))
