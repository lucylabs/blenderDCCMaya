"""Override layer (animLayer -override): layer key 7 replaces the base translateZ 3; weight 0.25 blends them."""
PARITY = {"issues": [111, 143], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateZ", t=1, v=3)
cmds.select(c)
lay = cmds.animLayer("layerA", override=True, addSelectedObjects=True)
cmds.setKeyframe(c, attribute="translateZ", t=1, v=7, animLayer=lay)
cmds.currentTime(1)
out_full = cmds.getAttr(c + ".translateZ")
cmds.animLayer(lay, edit=True, weight=0.25)
cmds.currentTime(1)
out_quarter = cmds.getAttr(c + ".translateZ")
out_override = cmds.animLayer(lay, q=True, override=True)
