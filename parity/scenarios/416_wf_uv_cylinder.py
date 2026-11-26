"""Workflow: UV a cylinder. Cylindrical projection on the sides, planar on the caps, unfold, layout."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "tol": {"uv": 1e-3}}

import maya.cmds as cmds

c = cmds.polyCylinder(r=1, h=3, sx=12, sy=2, n="can")[0]
cmds.polyCylindricalProjection(c + ".f[0:23]", ch=1)
cmds.polyPlanarProjection(c + ".f[24:25]", mapDirection="y", ch=1)
cmds.u3dUnfold(c, ite=1, p=0, bi=1, tf=1, ms=1024, rs=0)
cmds.u3dLayout(c, res=256, scl=1, spc=0.0078125, mar=0.0078125, box=(0, 1, 0, 1))
