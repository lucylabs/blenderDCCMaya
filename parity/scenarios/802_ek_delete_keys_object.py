"""Delete Keys on the object (cutKey -clear, no attribute): every channel's keys gone; values stay at the current time."""
# Note: the getAttr line below makes headless Maya evaluate the animated plugs at frame 5 before cutKey, as the GUI
# does when it draws; without it mayapy never pulls the curves and the deleted channels fall back to 0.
PARITY = {"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"],
          "note": "getAttr before cutKey: headless Maya keeps the evaluated pose only once the plugs were evaluated"}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=10)
cmds.setKeyframe(c, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateZ", t=10, v=45)
cmds.currentTime(5)
_pose = [cmds.getAttr(c + "." + a) for a in ("translateX", "rotateZ")]  # evaluate the keyed channels (see note)
cmds.cutKey(c, clear=True)
out_curves = cmds.keyframe(c, q=True, name=True)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateZ")]
