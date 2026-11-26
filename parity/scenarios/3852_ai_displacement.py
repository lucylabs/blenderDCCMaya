"""aiNoise -> displacementShader -> shading group displacementShader of an aiStandardSurface; mesh aiDispHeight / aiSubdiv settings."""
PARITY = {'dump': ['materials']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

plane = cmds.polyPlane(n="ground", sx=4, sy=4)[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
noise = cmds.shadingNode("aiNoise", asTexture=True)
disp = cmds.shadingNode("displacementShader", asShader=True)
cmds.connectAttr(noise + ".outColorR", disp + ".displacement")
cmds.connectAttr(disp + ".displacement", sg + ".displacementShader")
cmds.sets(plane, e=True, forceElement=sg)
shape = cmds.listRelatives(plane, s=True)[0]
cmds.setAttr(shape + ".aiSubdivType", 1)
cmds.setAttr(shape + ".aiSubdivIterations", 3)
cmds.setAttr(shape + ".aiDispHeight", 0.2)
out_conns = sorted(cmds.listConnections(sg, c=True, p=True, s=True, d=False))
out_disp = cmds.listConnections(disp, c=True, p=True)
out_shape = [cmds.getAttr(shape + "." + a) for a in ("aiSubdivType", "aiSubdivIterations", "aiDispHeight")]
