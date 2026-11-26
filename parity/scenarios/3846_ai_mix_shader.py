"""aiMixShader of two aiStandardSurface (shader1 / shader2, mix 0.3, mode), assigned to a sphere."""
PARITY = {'dump': ['materials']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

ball = cmds.polySphere(n="ball", sx=8, sy=6)[0]
a = cmds.shadingNode("aiStandardSurface", asShader=True, n="gold")
cmds.setAttr(a + ".metalness", 1.0)
cmds.setAttr(a + ".baseColor", 1.0, 0.77, 0.34)
b = cmds.shadingNode("aiStandardSurface", asShader=True, n="paint")
cmds.setAttr(b + ".baseColor", 0.1, 0.2, 0.7)
mix = cmds.shadingNode("aiMixShader", asShader=True)
cmds.connectAttr(a + ".outColor", mix + ".shader1")
cmds.connectAttr(b + ".outColor", mix + ".shader2")
cmds.setAttr(mix + ".mix", 0.3)
cmds.setAttr(mix + ".mode", 1)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=mix + "SG")
cmds.connectAttr(mix + ".outColor", sg + ".surfaceShader")
cmds.sets(ball, e=True, forceElement=sg)
out_mix = [cmds.getAttr(mix + ".mix"), cmds.getAttr(mix + ".mode"), cmds.getAttr(mix + ".shader1"),
           cmds.getAttr(mix + ".shader2")]
out_conns = sorted(cmds.listConnections(mix, c=True, p=True))
out_members = cmds.sets(sg, q=True)
