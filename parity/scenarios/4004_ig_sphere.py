"""Create Interactive Groom Splines on a sphere (radius 2, density 2, length 0.5, 4 CVs): splines along the interpolated vertex normals."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Interactive Groom Splines'], 'dump': ['xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared"}

import maya.cmds as cmds

plane = cmds.polySphere(r=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=2.0, length=0.5, cvCount=4, generatorSeed=1, createDefaultHair=True)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
