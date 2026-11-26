"""Maya ASCII: Display layer with a group: the group joins layerA, its child is moved into layerB (noRecurse) (scene of 355_layer_hierarchy)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

c = cmds.polyCube()[0]
g = cmds.group(c, n="grp")
la = cmds.createDisplayLayer(name="layerA", empty=True)
lb = cmds.createDisplayLayer(name="layerB", empty=True)
cmds.editDisplayLayerMembers(la, g, noRecurse=True)
cmds.editDisplayLayerMembers(lb, c, noRecurse=True)
out_a = sorted(cmds.editDisplayLayerMembers(la, query=True) or [])
out_b = sorted(cmds.editDisplayLayerMembers(lb, query=True) or [])
