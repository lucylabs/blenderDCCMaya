"""Display layers: hideOnPlayback on one layer, then delete a second layer (its member stays)."""
PARITY = {'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.select(a)
p = cmds.createDisplayLayer(name="pbLayer")
cmds.setAttr(p + ".hideOnPlayback", 1)
cmds.select(b)
d = cmds.createDisplayLayer(name="tmpLayer")
cmds.delete(d)
out_layers = sorted(l for l in cmds.ls(type="displayLayer") if l != "defaultLayer")
