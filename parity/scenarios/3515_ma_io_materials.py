"""Maya ASCII: two named materials (lambert red, blinn blue) on a cube, blinn on faces 0-1 only (scene of 315_io_materials)"""
PARITY = {'skip': ['uvs'], 'dump': ['materials'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
red = cmds.shadingNode("lambert", asShader=True, name="redMat")
cmds.setAttr(red + ".color", 1, 0, 0, type="double3")
blue = cmds.shadingNode("blinn", asShader=True, name="blueMat")
cmds.setAttr(blue + ".color", 0, 0, 1, type="double3")
sg_r = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="redMatSG")
cmds.connectAttr(red + ".outColor", sg_r + ".surfaceShader")
sg_b = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="blueMatSG")
cmds.connectAttr(blue + ".outColor", sg_b + ".surfaceShader")
cmds.sets(cube, e=True, forceElement=sg_r)
cmds.sets(cube + ".f[0:1]", e=True, forceElement=sg_b)
cmds.select(clear=True)
