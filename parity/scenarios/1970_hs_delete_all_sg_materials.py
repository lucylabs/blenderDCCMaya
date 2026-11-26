"""Hypershade > Edit > Delete All by Type > Shading Groups and Materials (DeleteAllShadingGroupsAndMaterials) with two blinns."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete All by Type/Shading Groups and Materials']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
c = cmds.polyCube(n="box2")[0]
for o in (b, c):
    m = cmds.shadingNode("blinn", asShader=True)
    cmds.select(o)
    cmds.hyperShade(assign=m)
mel.eval("DeleteAllShadingGroupsAndMaterials")
out_m = sorted(cmds.ls(materials=True))
out_sg = sorted(cmds.ls(type="shadingEngine"))
