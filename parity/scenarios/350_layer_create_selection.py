"""Display layer from the selection: createDisplayLayer -n propsLayer -num 1 with two cubes selected."""
PARITY = {'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.polySphere()
cmds.select(a, b)
out_layer = cmds.createDisplayLayer(name="propsLayer", number=1)
out_members = sorted(cmds.editDisplayLayerMembers(out_layer, query=True) or [])
