"""Mute an additive layer (animLayer -mute): evaluated value back to the base; unmute restores it."""
PARITY = {"issues": [111, 143], "tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="rotateY", t=1, v=10)
cmds.select(c)
lay = cmds.animLayer("layerA", addSelectedObjects=True)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=30, animLayer=lay)
cmds.currentTime(1)
out_on = cmds.getAttr(c + ".rotateY")
cmds.animLayer(lay, edit=True, mute=True)
cmds.currentTime(1)
out_muted = cmds.getAttr(c + ".rotateY")
cmds.animLayer(lay, edit=True, mute=False)
cmds.currentTime(1)
out_unmuted = cmds.getAttr(c + ".rotateY")
