"""Maya ASCII: Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected (scene of 350_layer_create_selection)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.polySphere()
cmds.select(a, b)
out_layer = cmds.createDisplayLayer(name="propsLayer", number=1)
out_members = sorted(cmds.editDisplayLayerMembers(out_layer, query=True) or [])
