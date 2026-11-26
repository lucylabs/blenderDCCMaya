"""geometryConstraint to a plane: a keyed locator (moving in Y) stays on the plane; sampled frames."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3}, "skip": ["uvs"], "accepted": "translate in-between samples not compared: mayapy's getAttr -time on a geometry-constrained translate returns neither the keyed curve nor the constrained position (frame 10: 2.8458 vs key 3 and constrained 4.2560; frame 1 Y 1.1255 vs key 5), i.e. Maya-side evaluation noise; keys and the constrained world positions (out_samples) are compared", "accepted_skip": {"anim_samples": ["stick.translateX", "stick.translateY"]}}

import maya.cmds as cmds

p = cmds.polyPlane(w=10, h=10, n="ground")[0]
cmds.rotate(0, 0, 20, p)
loc = cmds.spaceLocator(n="stick")[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=-2)
cmds.setKeyframe(loc, attribute="translateX", t=10, v=3)
cmds.setKeyframe(loc, attribute="translateY", t=1, v=5)
cmds.geometryConstraint(p, loc)
out_samples = {}
for f in (1, 5, 10):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.xform(loc, q=True, ws=True, t=True)
cmds.currentTime(5)
