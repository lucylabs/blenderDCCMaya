"""A Maya file texture (with its place2dTexture, the Hypershade way) on aiStandardSurface.baseColor and its outAlpha on opacity: connections both ways, getAttr of the connected plugs."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

sh = cmds.shadingNode("aiStandardSurface", asShader=True)
f = cmds.shadingNode("file", asTexture=True, isColorManaged=True)
p = cmds.shadingNode("place2dTexture", asUtility=True)
cmds.connectAttr(p + ".outUV", f + ".uvCoord")
cmds.connectAttr(p + ".outUvFilterSize", f + ".uvFilterSize")
cmds.setAttr(f + ".fileTextureName", "textures/brick.png", type="string")
cmds.connectAttr(f + ".outColor", sh + ".baseColor")
cmds.connectAttr(f + ".outAlpha", sh + ".specularRoughness")
out_sh = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_file = sorted(cmds.listConnections(f, c=True, p=True, s=False, d=True))
out_src = [cmds.listConnections(sh + ".baseColor", p=True), cmds.listConnections(sh + ".specularRoughness")]
out_types = cmds.listConnections(sh, s=True, d=False, t="file")
