"""aiStandardSurface with its shading group (sets -renderable -noSurfaceShader -empty, outColor -> surfaceShader), assigned to a cube (sets -forceElement); shading-group / material queries."""
PARITY = {'dump': ['materials']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

cube = cmds.polyCube(n="box")[0]
sh = cmds.shadingNode("aiStandardSurface", asShader=True, n="red_mtl")
cmds.setAttr(sh + ".baseColor", 0.8, 0.1, 0.1)
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=sh + "SG")
cmds.connectAttr(sh + ".outColor", sg + ".surfaceShader", force=True)
cmds.sets(cube, edit=True, forceElement=sg)
out_sg = sg
out_sg_conns = cmds.listConnections(sg + ".surfaceShader", c=True, p=True)
out_sh_conns = cmds.listConnections(sh, c=True, p=True)
out_shape_sgs = cmds.listConnections(cmds.listRelatives(cube, s=True)[0], type="shadingEngine")
out_members = cmds.sets(sg, q=True)
out_mats = cmds.ls(materials=True)
out_sgs = cmds.ls(type="shadingEngine")
out_ai = cmds.ls(type="aiStandardSurface")
