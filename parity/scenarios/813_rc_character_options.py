"""Control > Create Character Set (option box defaults: exclude visibility and scale): members."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

out_char = cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
out_members = sorted(cmds.character("hero", q=True))
out_type = cmds.nodeType("hero")
