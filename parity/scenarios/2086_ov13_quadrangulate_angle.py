"""Mesh > Quadrangulate (polyQuad -angle 10) of a triangulated cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Quadrangulate']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyTriangulate(b)
cmds.polyQuad(b, angle=10)
out_f = cmds.polyEvaluate(b, f=True)
