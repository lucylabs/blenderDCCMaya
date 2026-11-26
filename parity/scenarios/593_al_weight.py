"""Layer weight 0.5 on an additive layer (+4 in X): evaluated translateX halves the layer offset; weight query."""
PARITY = {"issues": [111, 143], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
cmds.select(c)
lay = cmds.animLayer("layerA", addSelectedObjects=True)
cmds.setKeyframe(c, attribute="translateX", t=1, v=4, animLayer=lay)
cmds.animLayer(lay, edit=True, weight=0.5)
cmds.currentTime(1)
out_tx = cmds.getAttr(c + ".translateX")
out_weight = cmds.animLayer(lay, q=True, weight=True)
