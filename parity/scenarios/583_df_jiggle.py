"""Deform > Jiggle (CreateJiggleDeformer, defaults) on a cube keyed 0 -> 5 in X over frames 1-5; frames stepped 1..8,
vtx[0] sampled on every frame (playback)."""
PARITY = {"issues": [112], "tol": {"pos": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(sx=2, sy=2, sz=2, n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=5, v=5)
cmds.select(c)
mel.eval("CreateJiggleDeformer")
out_pts = {}
for f in range(1, 9):          # like playback: every frame evaluated (the jiggle reads the previous frame)
    cmds.currentTime(f)
    out_pts[str(f)] = cmds.pointPosition(c + ".vtx[0]", world=True)
out_jiggle = cmds.ls(type="jiggle")
out_attrs = [cmds.getAttr("jiggle1." + a) for a in ("stiffness", "damping", "jiggleWeight")]
