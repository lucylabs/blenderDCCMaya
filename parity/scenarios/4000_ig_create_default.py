"""Generate > Create Interactive Groom Splines with the defaults (density 1 per cm2, length 1, width 1, 5 CVs) on a 10 x 10 plane: 100 splines straight along the normal."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Interactive Groom Splines'], 'dump': ['xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared"}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="description1", createDefaultHair=True)
out_desc = desc
out_count = cmds.xgmSplineQuery("description1_Shape", splineCount=True)
out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)
