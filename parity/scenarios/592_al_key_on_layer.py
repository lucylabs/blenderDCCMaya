"""Keys on an additive layer: base translateY 0 -> 4 over 1-10, layer translateY +2 at 1 and 10; evaluated values."""
PARITY = {"issues": [111, 143], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=10, v=4)
cmds.select(c)
lay = cmds.animLayer("layerA", addSelectedObjects=True)
cmds.setKeyframe(c, attribute="translateY", t=1, v=2, animLayer=lay)
cmds.setKeyframe(c, attribute="translateY", t=10, v=2, animLayer=lay)
out_samples = {}
for f in (1, 5, 10):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.getAttr(c + ".translateY")
cmds.currentTime(5)
