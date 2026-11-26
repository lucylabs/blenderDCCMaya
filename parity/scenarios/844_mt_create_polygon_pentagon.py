"""Mesh Tools > Create Polygon (polyCreateFacet) with five points in the XY plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Create Polygon']}

import maya.cmds as cmds

out_f = cmds.polyCreateFacet(p=[(0, 0, 0), (2, 0, 0), (3, 1.5, 0), (1, 3, 0), (-1, 1.5, 0)], n="penta")
