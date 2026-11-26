"""xgmSplineQuery: -isSplineDescription (description / mesh), -listBoundMeshes, -listSplineDescriptions, -listSelectedSplineDescriptions, -splineCount."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Interactive Groom Splines'], 'dump': ['xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared"}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
out_is = cmds.xgmSplineQuery("groom_Shape", isSplineDescription=True)
out_is_mesh = cmds.xgmSplineQuery(plane, isSplineDescription=True)
out_bound = cmds.xgmSplineQuery("groom_Shape", listBoundMeshes=True)
out_list = cmds.xgmSplineQuery(listSplineDescriptions=True)
cmds.select(clear=True)
out_sel_none = cmds.xgmSplineQuery(listSelectedSplineDescriptions=True)
cmds.select("groom")
out_sel = cmds.xgmSplineQuery(listSelectedSplineDescriptions=True)
