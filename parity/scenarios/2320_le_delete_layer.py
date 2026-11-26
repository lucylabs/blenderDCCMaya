"""Layer Editor > Layers > Delete Selected Layers (delete L1): members back on the default layer, visible."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Layer Editor/Layers/Delete Selected Layers'], 'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
k = cmds.polyCone(n="cone")[0]
cmds.createDisplayLayer(a, c, name="L1", noRecurse=True)
cmds.setAttr("L1.visibility", 0)
cmds.delete("L1")
out_layers = sorted(cmds.ls(type="displayLayer"))
out_dl = sorted(cmds.editDisplayLayerMembers("defaultLayer", q=True) or [])
