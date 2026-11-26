"""Mesh > Clipboard Actions > Copy Attributes / Paste Attributes (polyClipboard -uv): the top face of a planar-mapped cube copied, pasted onto a second cube."""
PARITY = {'limit': "Maya gives coincident UVs separate ids; Blender's per-corner UVs can't (only the UV count differs)", 'tol': {}, 'skip': [], 'menu': ['Mesh/Clipboard Actions/Copy Attributes', 'Mesh/Clipboard Actions/Paste Attributes']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.polyPlanarProjection(a + ".f[*]", md="y")
b = cmds.polyCube(n="boxB")[0]
cmds.move(3, 0, 0, b)
cmds.select(a + ".f[1]")
cmds.polyClipboard(copy=True, uvCoordinates=True)
cmds.select(b)
cmds.polyClipboard(paste=True, uvCoordinates=True)
