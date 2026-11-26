"""Generate > Create Description: Splines, Random placement, Placing and shaping guides (xgenm.createDescription collection1 / description1 / Spline / Random / Renderman / Guides)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Description...'], 'dump': ['xgen']}

import maya.cmds as cmds

import os
import xgenm as xg
xg.setProjectPath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "b40", "xgproj") + "/")
plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]
cmds.select(plane)
out_desc = xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")
out_palettes = list(xg.palettes())
out_descs = list(xg.descriptions("collection1"))
out_objects = {d: list(xg.objects("collection1", d)) for d in out_descs}
out_attrs = {d: {o: {a: xg.getAttr(a, "collection1", d, o) for a in xg.allAttrs("collection1", d, o)} for o in out_objects[d]} for d in out_descs}
out_desc_attrs = {d: {a: xg.getAttr(a, "collection1", d) for a in xg.allAttrs("collection1", d)} for d in out_descs}
out_nodes = sorted([n, cmds.nodeType(n)] for n in cmds.ls(type=["xgmPalette", "xgmDescription"]))
