"""Maya ASCII: an aiStandardSurface / aiImage / aiNormalMap network with its shading group on a cube, saved and read back (File > Import of Maya's .ma, the kit's .ma opened in Maya)."""
PARITY = {'import': ['ma'], 'reexport': ['ma'], 'dump': ['materials']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

cube = cmds.polyCube(n="box")[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True, n="wood_mtl")
cmds.setAttr(sh + ".specularRoughness", 0.35)
cmds.setAttr(sh + ".coat", 0.5)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="wood_mtlSG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader")
img = cmds.shadingNode("aiImage", asTexture=True, n="wood_tex")
cmds.setAttr(img + ".filename", "textures/wood_diffuse.png", type="string")
cmds.connectAttr(img + ".outColor", sh + ".baseColor")
nm = cmds.shadingNode("aiNormalMap", asUtility=True)
cmds.connectAttr(nm + ".outValue", sh + ".normalCamera")
cmds.sets(cube, e=True, forceElement=sg)
out_conns = sorted(cmds.listConnections(sh, c=True, p=True, s=True, d=False))
