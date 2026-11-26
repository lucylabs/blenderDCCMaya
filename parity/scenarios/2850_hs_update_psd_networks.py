"""Hypershade > Edit > Update PSD Networks (HypershadeUpdatePSDNetworks) of a selected psdFileTex on a lambert."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Update PSD Networks']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")
P = os.path.join(D, "layers2.psd")
m = cmds.shadingNode("lambert", asShader=True, n="mat")
t = cmds.shadingNode("psdFileTex", asTexture=True, n="psd1")
cmds.setAttr(t + ".fileTextureName", P, type="string")
cmds.connectAttr(t + ".outColor", m + ".color")
cmds.select(t)
mel.eval('HypershadeUpdatePSDNetworks')
out_tex = sorted((n, cmds.nodeType(n)) for n in cmds.ls(textures=True))
out_col = cmds.listConnections(m + ".color", plugs=True)
out_sel = cmds.ls(sl=True)
out_img = sorted(os.path.splitext(os.path.basename(cmds.getAttr(n + ".fileTextureName")))[0] for n in cmds.ls(type="file"))
out_ls = [cmds.getAttr(n + ".layerSetName") for n in sorted(cmds.ls(type="psdFileTex"))]
