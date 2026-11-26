"""Hypershade > Edit > Select All by Type > Utilities (HypershadeSelectUtilities)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Select All by Type/Utilities']}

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
cmds.select(clear=True)
mel.eval("HypershadeSelectUtilities")
out_sel = sorted(cmds.ls(sl=True))
