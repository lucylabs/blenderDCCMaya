"""Mesh > Transfer Vertex Order (TransferVertexOrder): three vertices of a reordered copy, then the source."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Transfer Vertex Order']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyPlane(n="src", w=2, h=2, sx=2, sy=2)[0]
b = cmds.polyPlane(n="dst", w=2, h=2, sx=2, sy=2)[0]
cmds.move(3, 0, 0, b)
cmds.select(a + ".vtx[0]", a + ".vtx[1]", a + ".vtx[3]", b + ".vtx[0]", b + ".vtx[1]", b + ".vtx[3]")
mel.eval("TransferVertexOrder")
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
