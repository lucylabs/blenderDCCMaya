"""rename with # (box#), a clashing name and a name with an invalid character."""
PARITY = {"issues": [477, 534], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
d = cmds.polyCube()[0]
out_a = cmds.rename(a, "box#")
out_b = cmds.rename(b, "box#")
out_c = cmds.rename(c, "box1")
out_d = cmds.rename(d, "my box")
out_shapes = [cmds.listRelatives(n, shapes=True)[0] for n in (out_a, out_b, out_c, out_d)]
