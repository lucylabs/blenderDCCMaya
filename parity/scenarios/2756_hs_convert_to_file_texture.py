"""Hypershade > Edit > Convert to File Texture (Maya Software) (convertSolidTx, the menu's 256x256 default) of a ramp on a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Convert to File Texture (Maya Software)']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
p = cmds.polyPlane(n="pl", w=2, h=2)[0]
m = cmds.shadingNode("lambert", asShader=True, n="mat")
r = cmds.shadingNode("ramp", asTexture=True, n="rmp")
cmds.connectAttr(r + ".outColor", m + ".color")
cmds.select(p)
cmds.hyperShade(assign=m)
out_f = cmds.convertSolidTx(m + ".color", p, resolutionX=256, resolutionY=256, fileImageName=os.path.join(D, "conv_ramp.iff"))
out_tex = sorted(cmds.ls(textures=True))
out_mat = sorted(cmds.ls(materials=True))
