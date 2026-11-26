"""Key > Create Character Set (character) on a cube with -excludeScale -excludeVisibility; members query."""
PARITY = {"issues": [103, 104], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
ch = cmds.character(c, name="hero", excludeScale=True, excludeVisibility=True)
out_name = ch
out_members = sorted(cmds.character(ch, q=True))
out_type = cmds.nodeType(ch)
