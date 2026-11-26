"""Toon > Convert Toon To Polygons (ConvertPaintEffectsToPoly) of a sphere's toon outline."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Convert Toon To Polygons'], 'limit': "Maya's Paint Effects renderer grows the toon line tubes (MainShape: 245 points, 480 triangles, 5-sided tubes along the sphere's profile seen from persp; its listHistory reaches polySphere1 through pfxToon1); Blender has no Paint Effects renderer, so the kit's MainShape is empty with no history; names, hierarchy, selection and query results match"}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.select(b)
mel.eval("AssignNewPfxToon")
cmds.select(cmds.listRelatives(cmds.ls(type="pfxToon")[0], parent=True))
mel.eval("ConvertPaintEffectsToPoly")
out_pt = sorted(cmds.ls(type="pfxToon"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_nm = len(cmds.ls(type="mesh", noIntermediate=True))
