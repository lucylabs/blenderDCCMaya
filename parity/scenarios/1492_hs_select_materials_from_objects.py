"""Hypershade > Edit > Select Materials from Objects (hyperShade -smn) with two cubes of different blinns selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Select Materials from Objects']}

import maya.cmds as cmds

out_mats = []
for i in range(3):
    b = cmds.polyCube(n="box%d" % i)[0]
    cmds.move(i * 2, 0, 0, b)
for i, name in ((0, "red"), (1, "blue")):
    m = cmds.shadingNode("blinn", asShader=True, n=name)
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=name + "SG")
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets("box%d" % i, e=True, forceElement=sg)
cmds.select("box0", "box1")
cmds.hyperShade(smn=True)
out_sel = sorted(cmds.ls(sl=True))
