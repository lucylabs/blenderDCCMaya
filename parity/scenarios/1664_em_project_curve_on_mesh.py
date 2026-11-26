"""Edit Mesh > Project Curve on Mesh (polyProjectCurve, direction -Y) of a circle onto a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Project Curve on Mesh']}

import maya.cmds as cmds

p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
out_n = cmds.polyProjectCurve(p, c, direction=(0, -1, 0), ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
