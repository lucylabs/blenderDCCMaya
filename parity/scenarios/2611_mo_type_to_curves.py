"""Modify > Convert > Type to Curves (ConvertTypeCapsToCurves) of a polygon type object."""
PARITY = {'limit': "needs Maya's Type node mesh (its bundled font tessellation, 1715 vertices with the remesh / shell history); Blender's text engine can't make that mesh", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Type to Curves']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreatePolygonType")
ty = cmds.ls(type="type")[0]
cmds.select(cmds.listConnections(ty + ".outputMesh", destination=True, source=False) or ty)
mel.eval("ConvertTypeCapsToCurves")
out_nc = len(cmds.ls(type="nurbsCurve"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
