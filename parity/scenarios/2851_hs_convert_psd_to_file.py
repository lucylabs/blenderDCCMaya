"""Hypershade > Edit > Convert PSD to File Texture (HypershadeConvertPSDToFileTexture) of a selected psdFileTex: a file texture of the Composite layer set in the images rule (Maya writes IFF, the kit PNG: the image name is compared)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Convert PSD to File Texture']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")
P = os.path.join(D, "layers2.psd")
m = cmds.shadingNode("lambert", asShader=True, n="mat")
t = cmds.shadingNode("psdFileTex", asTexture=True, n="psd1")
cmds.setAttr(t + ".fileTextureName", P, type="string")
cmds.connectAttr(t + ".outColor", m + ".color")
_rule = cmds.workspace(fileRuleEntry="images")
cmds.workspace(fileRule=["images", os.path.join(D, "images")])
cmds.select(t)
mel.eval("HypershadeConvertPSDToFileTexture")
out_tex = sorted((n, cmds.nodeType(n)) for n in cmds.ls(textures=True))
out_col = cmds.listConnections(m + ".color", plugs=True)
out_sel = cmds.ls(sl=True)
out_img = sorted(os.path.splitext(os.path.basename(cmds.getAttr(n + ".fileTextureName")))[0] for n in cmds.ls(type="file"))
out_ls = [cmds.getAttr(n + ".layerSetName") for n in sorted(cmds.ls(type="psdFileTex"))]
cmds.workspace(fileRule=["images", _rule])
