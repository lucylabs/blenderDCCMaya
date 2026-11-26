"""softMod with falloffCenter (2, 0, 1), radius 1.5, handle translate (0, 0.5, 0) and rotate (0, 0, 20)."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=6, h=6, sx=12, sy=12, n="sheet")[0]
sm, smh = cmds.softMod(p, falloffRadius=1.5, falloffCenter=(2, 0, 1))
cmds.setAttr(smh + ".translate", 0, 0.5, 0)
cmds.setAttr(smh + ".rotate", 0, 0, 20)
out_names = [sm, smh]
