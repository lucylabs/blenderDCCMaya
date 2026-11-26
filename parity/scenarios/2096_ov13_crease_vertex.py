"""Mesh > Smooth Proxy > Crease Tool (polyCrease -vertexValue 3) on two cube vertices."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth Proxy/Crease Tool']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyCrease(b + ".vtx[0]", b + ".vtx[1]", vertexValue=3)
out_c = cmds.polyCrease(b + ".vtx[0:7]", q=True, vertexValue=True)
