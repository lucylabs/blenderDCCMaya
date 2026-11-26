"""Deformer stack on one plane: cluster, deltaMush, softMod; listHistory deformers order and counts by type."""
PARITY = {"issues": [112, 129], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="sheet")[0]
cl, clh = cmds.cluster(p + ".vtx[12]", n="c1")
cmds.move(0, 1, 0, clh, r=True)
dm = cmds.deltaMush(p)[0]
sm, smh = cmds.softMod(p, falloffRadius=1, falloffCenter=(-2, 0, -2))
cmds.move(0, -0.5, 0, smh, r=True)
out_stack = cmds.ls(cmds.listHistory(p), type="geometryFilter")
out_counts = [len(cmds.ls(type=t)) for t in ("cluster", "deltaMush", "softMod")]
