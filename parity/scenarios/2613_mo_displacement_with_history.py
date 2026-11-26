"""Modify > Convert > Displacement to Polygons with History (SetupAnimatedDisplacement) of a plane with a noise displacement."""
PARITY = {'limit': "the displaced points come from Maya's noise texture (its own noise function, not public) baked through its displacement tessellation (25 vertices / 32 triangles); Blender's noise textures give other values", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Displacement to Polygons with History']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="pl", w=2, h=2, sx=4, sy=4)[0]
m = cmds.shadingNode("lambert", asShader=True, n="mat")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="matSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
d = cmds.shadingNode("displacementShader", asShader=True, n="disp")
n = cmds.shadingNode("noise", asTexture=True, n="nz")
cmds.connectAttr(n + ".outAlpha", d + ".displacement")
cmds.connectAttr(d + ".displacement", sg + ".displacementShader")
cmds.sets(p, e=True, forceElement=sg)
cmds.select(p)
mel.eval("SetupAnimatedDisplacement")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
