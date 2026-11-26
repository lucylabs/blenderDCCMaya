"""Mesh > Extract (polyChipOff -duplicate 0 -keepFacesTogether 1 -ltz 0.3) without separating."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extract']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyChipOff(b + ".f[1]", b + ".f[2]", duplicate=False, keepFacesTogether=True, localTranslateZ=0.3)
