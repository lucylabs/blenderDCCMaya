"""Maya ASCII: Display layer types: one layer Template (displayType 1), one Reference (2) (scene of 353_layer_display_type)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polySphere()[0]
cmds.select(a)
t = cmds.createDisplayLayer(name="templateLayer")
cmds.select(b)
r = cmds.createDisplayLayer(name="refLayer")
cmds.setAttr(t + ".displayType", 1)
cmds.setAttr(r + ".displayType", 2)
out_types = [cmds.getAttr(t + ".displayType"), cmds.getAttr(r + ".displayType")]
