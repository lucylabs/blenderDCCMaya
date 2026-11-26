"""Mesh > Triangulate (polyTriangulate) of two cube faces only."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Triangulate']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyTriangulate(b + ".f[0]", b + ".f[3]")
out_f = cmds.polyEvaluate(b, f=True)
