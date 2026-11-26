"""XGen Editor > Modifiers: add Noise, Clumping, Cut and Coil modules (xgenm.addFXModule)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Description...'], 'dump': ['xgen']}

import maya.cmds as cmds

import os
import xgenm as xg
xg.setProjectPath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "b40", "xgproj") + "/")
plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]
cmds.select(plane)
xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")
out_added = [xg.addFXModule("collection1", "description1", t) for t in ("NoiseFXModule", "ClumpingFXModule", "CutFXModule", "CoilFXModule")]
out_fx = list(xg.fxModules("collection1", "description1"))
out_fx_types = [xg.fxModuleType("collection1", "description1", m) for m in out_fx]
out_palettes = list(xg.palettes())
out_descs = list(xg.descriptions("collection1"))
out_objects = {d: list(xg.objects("collection1", d)) for d in out_descs}
out_attrs = {d: {o: {a: xg.getAttr(a, "collection1", d, o) for a in xg.allAttrs("collection1", d, o)} for o in out_objects[d]} for d in out_descs}
out_desc_attrs = {d: {a: xg.getAttr(a, "collection1", d) for a in xg.allAttrs("collection1", d)} for d in out_descs}
out_nodes = sorted([n, cmds.nodeType(n)] for n in cmds.ls(type=["xgmPalette", "xgmDescription"]))
