"""Maya ASCII: editDisplayLayerMembers: an empty layer gets two cubes, then one is moved back to defaultLayer (scene of 351_layer_members_edit)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
lay = cmds.createDisplayLayer(name="geoLayer", empty=True)
cmds.editDisplayLayerMembers(lay, a, b, noRecurse=True)
cmds.editDisplayLayerMembers("defaultLayer", b, noRecurse=True)
out_members = sorted(cmds.editDisplayLayerMembers(lay, query=True) or [])
out_layer_of_b = cmds.listConnections(b + ".drawOverride", type="displayLayer")
