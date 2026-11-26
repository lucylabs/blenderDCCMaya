"""XGen Editor > Delete Description (xgenm.deleteDescription): the collection stays."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Description...'], 'dump': ['xgen']}

import maya.cmds as cmds

import os
import xgenm as xg
xg.setProjectPath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "b40", "xgproj") + "/")
plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]
cmds.select(plane)
xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")
out_deleted = xg.deleteDescription("collection1", "description1")
out_palettes = list(xg.palettes())
out_descs = list(xg.descriptions("collection1"))
out_nodes = sorted([n, cmds.nodeType(n)] for n in cmds.ls(type=["xgmPalette", "xgmDescription"]))
