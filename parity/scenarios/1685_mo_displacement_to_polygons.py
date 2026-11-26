"""Modify > Convert > Displacement to Polygons (DisplacementToPolygon) of a plane with a checker displacement."""
PARITY = {'limit': "Maya tessellates through its renderer's displacement approximation (64 quads -> 1152 triangles, 673 vertices here; not a public algorithm) and samples the texture per vertex; the kit's copy keeps the 64 quads and moves them by the one displacement value getAttr gives (no per-vertex texture lookup). Names, transform, shape, history and selection match", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Displacement to Polygons']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="p", w=4, h=4, sx=8, sy=8)[0]
m = cmds.shadingNode("lambert", asShader=True, n="dispMat")
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="dispMatSG")
cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
ck = cmds.shadingNode("checker", asTexture=True, n="chk")
ds = cmds.shadingNode("displacementShader", asShader=True, n="disp")
cmds.connectAttr(ck + ".outAlpha", ds + ".displacement")
cmds.connectAttr(ds + ".displacement", sg + ".displacementShader")
cmds.sets(p, e=True, forceElement=sg)
cmds.select(p)
mel.eval("DisplacementToPolygon")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
