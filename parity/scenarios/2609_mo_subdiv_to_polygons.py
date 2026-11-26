"""Modify > Convert > Subdiv to Polygons (TesselateSubdivSurface, default options) of a subdiv cube."""
PARITY = {'limit': "Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node (polyToSubdiv); the kit can't make subdiv nodes", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Subdiv to Polygons']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
sd = cmds.polyToSubdiv(b, n="sub")[0]
cmds.select(sd)
mel.eval("TesselateSubdivSurface")
out_sd = sorted(cmds.ls(type="subdiv"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
