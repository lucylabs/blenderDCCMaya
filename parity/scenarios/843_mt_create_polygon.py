"""Mesh Tools > Create Polygon (polyCreateFacet) with four points: one quad."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Create Polygon']}

import maya.cmds as cmds

out_f = cmds.polyCreateFacet(p=[(0, 0, 0), (2, 0, 0), (2, 0, -2), (0, 0, -2)], n="quad")
