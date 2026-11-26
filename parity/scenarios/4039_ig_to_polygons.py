"""Generate > Convert Interactive Groom to Polygons (xgmSplineGeometryConvert, no joints): one combined card mesh, 2 vertices per CV."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Generate/Convert Interactive Groom to Polygons...'], 'dump': ['xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared; card orientation faces the current view's camera (none headless)"}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
cmds.select("groom")
cmds.xgmSplineGeometryConvert("groom_Shape", createGuideJoints=False, createStripJoints=False, autoBindSkin=False)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
out_meshes = sorted(cmds.ls(type="mesh"))
out_counts = [cmds.polyEvaluate(m, vertex=True, face=True) for m in out_meshes]
