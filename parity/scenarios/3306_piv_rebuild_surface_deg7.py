"""Surfaces > Rebuild with Degree U / V 7 (rebuildSurface -du 7 -dv 7 -su 2 -sv 3) of a bent NURBS plane: Maya keeps degree 7 (Blender draws order 6 at most; the kit keeps Maya's surface)."""
PARITY = {'dump': ['nurbs'], 'skip': ['uvs'], 'menu': ['Surfaces/Rebuild'], 'tol': {'pos': 1e-3}}

import maya.cmds as cmds

s = cmds.nurbsPlane(n="sheet", u=4, v=4, w=4, ax=(0, 1, 0), ch=False)[0]
cmds.move(0, 1.5, 0, s + ".cv[2][2]", r=True)
cmds.move(0, -0.5, 0, s + ".cv[1][4]", r=True)
r = cmds.rebuildSurface(s, rpo=True, rt=0, su=2, sv=3, du=7, dv=7, kr=0, dir=2, ch=False)
out_deg = [cmds.getAttr(s + ".degreeU"), cmds.getAttr(s + ".degreeV")]
out_spans = [cmds.getAttr(s + ".spansU"), cmds.getAttr(s + ".spansV")]
out_pt = cmds.pointOnSurface(s, u=0.37, v=0.61, position=True)
