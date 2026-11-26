"""Mesh Tools > Target Weld (polyMergeVertex -mergeToComponents) vertex 0 onto vertex 1 of a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Target Weld']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
out_node = cmds.polyMergeVertex(g + ".vtx[0]", g + ".vtx[1]", alwaysMergeTwoVertices=True, mergeToComponents=g + ".vtx[1]")
out_v = cmds.polyEvaluate(g, v=True)
