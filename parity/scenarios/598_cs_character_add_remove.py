"""character -add / -remove of attributes and a second object; members query after each."""
PARITY = {"issues": [103, 104], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
ch = cmds.character(a + ".translateX", name="hero")
cmds.character(a + ".translateY", b + ".rotateZ", add=ch)
out_added = sorted(cmds.character(ch, q=True))
cmds.character(a + ".translateX", remove=ch)
out_removed = sorted(cmds.character(ch, q=True))
