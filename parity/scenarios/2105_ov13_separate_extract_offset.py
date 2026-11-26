"""Mesh > Extract (polyChipOff -keepFacesTogether 0, separate) of two faces of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extract']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyChipOff(b + ".f[0]", b + ".f[1]", duplicate=False, keepFacesTogether=False)
parts = cmds.polySeparate(b)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
