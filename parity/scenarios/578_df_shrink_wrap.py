"""Deform > Shrink Wrap (CreateShrinkWrap, default options): a 6x6 plane above a sphere wrapped onto it."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(r=1, sx=12, sy=8, n="target")[0]
p = cmds.polyPlane(w=3, h=3, sx=4, sy=4, n="wrapped")[0]
cmds.move(0, 1.5, 0, p)
cmds.select(p, s)
mel.eval("CreateShrinkWrap")
out_sw = cmds.ls(type="shrinkWrap")
out_proj = [cmds.getAttr(n + ".projection") for n in out_sw]
