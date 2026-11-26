"""Deform > Soft Modification (softMod -falloffRadius 2 at the plane centre): handle moved up 1."""
PARITY = {"issues": [112], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=6, h=6, sx=6, sy=6, n="sheet")[0]
sm, smh = cmds.softMod(p, falloffRadius=2.0, falloffCenter=(0, 0, 0))
cmds.move(0, 1, 0, smh, r=True)
out_names = [sm, smh]
out_attrs = [cmds.getAttr(sm + ".falloffRadius"), cmds.getAttr(sm + ".falloffMode"),
             cmds.getAttr(sm + ".falloffAroundSelection")]
