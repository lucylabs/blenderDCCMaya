"""New scene materials: ls -materials, initialShadingGroup's surface shader, lambert1's shading engines."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

cmds.file(new=True, f=True)
out_materials = cmds.ls(materials=True)
out_initial_sg_shader = cmds.listConnections("initialShadingGroup.surfaceShader")
out_lambert1_sgs = cmds.listConnections("lambert1", t="shadingEngine")
