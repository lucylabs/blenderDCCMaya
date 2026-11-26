"""Rename an aiStandardSurface and its aiImage (connections follow), delete the texture (its connection goes, the shader keeps the last value), delete the shader; ls -type / -materials after each."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

sh = cmds.shadingNode("aiStandardSurface", asShader=True)
img = cmds.shadingNode("aiImage", asTexture=True)
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
sh2 = cmds.rename(sh, "skin_mtl")
img2 = cmds.rename(img, "skin_tex")
out_names = [sh2, img2]
out_conns = cmds.listConnections(sh2, c=True, p=True, s=True, d=False)
out_ls = [cmds.ls(type="aiStandardSurface"), cmds.ls(type="aiImage"), cmds.ls(materials=True)]
cmds.delete(img2)
out_after_tex = [cmds.listConnections(sh2, s=True, d=False), cmds.getAttr(sh2 + ".baseColor"),
                 cmds.objExists("skin_tex"), cmds.ls(textures=True)]
cmds.delete(sh2)
out_after_sh = [cmds.objExists("skin_mtl"), cmds.ls(type="aiStandardSurface"), cmds.ls(materials=True)]
