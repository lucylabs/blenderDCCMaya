"""Generate > Cache > Export Cache (xgmSplineCache -export, Alembic) read back with AbcImport: the splines as NURBS curves (splines-to-curves export)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Cache/Export Cache'], 'dump': ['nurbs', 'xgen'], 'limit': "root placement: XGen's own seeded random generator (the kit spreads area x density splines with Blender's random generator; Maya's generator also drops a few roots: 49 of 50 at density 0.5, 1 of 2 at 0.02, 96 on a 49.7 cm2 sphere at density 2); CV counts, lengths, widths, history and node values are compared", 'todo': 'xgmSplineCache -export / AbcImport of the spline groups'}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
import os
import tempfile
path = os.path.join(tempfile.mkdtemp(), "ig_cache_to_curves.abc")
cmds.select("groom")
cmds.loadPlugin("AbcImport", quiet=True)
cmds.xgmSplineCache(export=True, j=['-file %s -df "ogawa" -fr 1 1 -step 1 -wfw -obj groom' % path])
cmds.delete("groom")
cmds.AbcImport(path)
out_curves = len(cmds.ls(type="nurbsCurve"))
