"""Edit Mesh > Reorder Vertices (ReorderVertex) with three vertices of a plane selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Reorder Vertices']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="pl", w=2, h=2, sx=2, sy=2)[0]
cmds.select(p + ".vtx[4]", p + ".vtx[5]", p + ".vtx[8]")
mel.eval("ReorderVertex")
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
