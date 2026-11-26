"""Edit > Duplicate of an aiStandardSurface (duplicate) and of its network (duplicate -upstreamNodes): names, values and connections of the copies."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

sh = cmds.shadingNode("aiStandardSurface", asShader=True)
cmds.setAttr(sh + ".metalness", 0.7)
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
d1 = cmds.duplicate(sh)
out_d1 = [d1, cmds.getAttr(d1[0] + ".metalness"), cmds.listConnections(d1[0], s=True, d=False)]
d2 = cmds.duplicate(sh, upstreamNodes=True)
out_d2 = [d2, cmds.listConnections(d2[0], c=True, p=True, s=True, d=False)]
out_ls = [cmds.ls(type="aiStandardSurface"), cmds.ls(type="aiImage")]
