"""Workflow: shared UV layout of a set. Cube and cylinder with planar / auto UVs, combined, one u3dLayout for both."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "tol": {"uv": 1e-3}}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCylinder(r=0.5, h=1, sx=8)[0]
cmds.move(2, 0, 0, b)
cmds.polyAutoProjection(a + ".f[*]", ch=1)
cmds.polyAutoProjection(b + ".f[*]", ch=1)
m = cmds.polyUnite(a, b, ch=1, n="set_geo")[0]
cmds.u3dLayout(m, res=256, scl=1, spc=0.0078125, mar=0.0078125, box=(0, 1, 0, 1))
