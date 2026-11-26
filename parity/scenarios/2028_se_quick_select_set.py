"""Select > Quick Select Sets / Trax Editor > Create > Quick Select Set (sets -text gCharacterSet), then selecting it."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Quick Select Sets', 'Trax Editor/Create/Quick Select Set...']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
c = cmds.polySphere(n="c")[0]
cmds.polyCone(n="d")
qs = cmds.sets(a, c, text="gCharacterSet", n="qs1")
out_text = cmds.sets(qs, q=True, text=True)
cmds.select(clear=True)
cmds.select(qs)
out_sel = sorted(cmds.ls(sl=True))
