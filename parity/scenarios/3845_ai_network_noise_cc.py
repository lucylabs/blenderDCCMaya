"""aiNoise -> aiColorCorrect -> aiStandardSurface.baseColor, aiRange -> coatRoughness, aiBump2d (bumpMap from aiCellNoise) -> normalCamera, aiCurvature -> aiRampRgb.input."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

sh = cmds.shadingNode("aiStandardSurface", asShader=True)
noise = cmds.shadingNode("aiNoise", asTexture=True)
cc = cmds.shadingNode("aiColorCorrect", asUtility=True)
rng = cmds.shadingNode("aiRange", asUtility=True)
cell = cmds.shadingNode("aiCellNoise", asTexture=True)
bump = cmds.shadingNode("aiBump2d", asUtility=True)
curv = cmds.shadingNode("aiCurvature", asTexture=True)
ramp = cmds.shadingNode("aiRampRgb", asUtility=True)
cmds.setAttr(noise + ".octaves", 4)
cmds.setAttr(noise + ".color1", 0.1, 0.1, 0.1)
cmds.setAttr(cc + ".saturation", 0.5)
cmds.setAttr(cc + ".gamma", 1.2)
cmds.setAttr(rng + ".outputMax", 0.4)
cmds.setAttr(bump + ".bumpHeight", 0.2)
cmds.connectAttr(noise + ".outColor", cc + ".input")
cmds.connectAttr(cc + ".outColor", sh + ".baseColor")
cmds.connectAttr(noise + ".outColor", rng + ".input")
cmds.connectAttr(rng + ".outColorR", sh + ".coatRoughness")
cmds.connectAttr(cell + ".outColorR", bump + ".bumpMap")
cmds.connectAttr(bump + ".outValue", sh + ".normalCamera")
cmds.connectAttr(curv + ".outColorR", ramp + ".input")
cmds.connectAttr(ramp + ".outColor", sh + ".sheenColor")
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_all = {x: cmds.listConnections(x, c=True, p=True) for x in (noise, cc, rng, cell, bump, curv, ramp)}
out_textures = cmds.ls(textures=True)
out_utils = sorted(cmds.ls(type=["aiColorCorrect", "aiRange", "aiBump2d", "aiRampRgb"]))
