"""Display > Object Display > Template / Untemplate (toggle -template -state) on a cube; template attribute."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.toggle(a, b, template=True, state=True)
out_on = [cmds.getAttr(a + ".template"), cmds.getAttr(b + ".template")]
cmds.toggle(b, template=True, state=False)
out_off = [cmds.getAttr(a + ".template"), cmds.getAttr(b + ".template")]
