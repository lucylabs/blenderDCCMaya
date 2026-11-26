"""Workflow: UV a box. Automatic projection, sew the top to the front, cut one edge, unfold, layout."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "tol": {"uv": 1e-3}}

import maya.cmds as cmds

box = cmds.polyCube(w=2, h=1, d=1, n="box")[0]
cmds.polyAutoProjection(box + ".f[*]", ch=1)
cmds.polyMapSewMove(box + ".e[1]", ch=1)
cmds.polyMapCut(box + ".e[5]", ch=1)
cmds.u3dUnfold(box, ite=1, p=0, bi=1, tf=1, ms=1024, rs=0)
cmds.u3dLayout(box, res=256, scl=1, spc=0.0078125, mar=0.0078125, box=(0, 1, 0, 1))
out_uvs = cmds.polyEvaluate(box, uvcoord=True)
