"""aiImage -> aiStandardSurface.baseColor, aiImage -> aiNormalMap -> normalCamera, aiImage.outColorR -> specularRoughness; listConnections and listHistory of the shading group."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

sh = cmds.shadingNode("aiStandardSurface", asShader=True)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
col = cmds.shadingNode("aiImage", asTexture=True, n="diffuse_tex")
cmds.setAttr(col + ".filename", "textures/wood_diffuse.png", type="string")
nrm = cmds.shadingNode("aiImage", asTexture=True, n="normal_tex")
cmds.setAttr(nrm + ".filename", "textures/wood_normal.png", type="string")
cmds.setAttr(nrm + ".colorSpace", "Raw", type="string")
rough = cmds.shadingNode("aiImage", asTexture=True, n="rough_tex")
nm = cmds.shadingNode("aiNormalMap", asUtility=True)
cmds.connectAttr(col + ".outColor", sh + ".baseColor")
cmds.connectAttr(nrm + ".outColor", nm + ".input")
cmds.connectAttr(nm + ".outValue", sh + ".normalCamera")
cmds.connectAttr(rough + ".outColorR", sh + ".specularRoughness")
cmds.setAttr(nm + ".strength", 0.5)
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
out_dst = cmds.listConnections(col, s=False, d=True, p=True)
out_nm = cmds.listConnections(nm, c=True, p=True)
out_hist = sorted(cmds.listHistory(sg) or [])
out_src = cmds.listConnections(sh + ".baseColor", s=True, d=False)
out_conn = [cmds.isConnected(col + ".outColor", sh + ".baseColor"), cmds.isConnected(nm + ".outValue",
                                                                                     sh + ".baseColor")]
cmds.disconnectAttr(rough + ".outColorR", sh + ".specularRoughness")
out_after = [cmds.listConnections(sh + ".specularRoughness"), cmds.getAttr(sh + ".specularRoughness")]
