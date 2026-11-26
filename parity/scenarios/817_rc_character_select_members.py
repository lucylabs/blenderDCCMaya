"""Control > Select Character Set Members: select the objects of the set's members."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

s = cmds.polySphere(n="ball")[0]
cmds.character(c, s, name="hero", excludeVisibility=True, excludeScale=True)
cmds.select(clear=True)
cmds.select(cmds.character("hero", q=True, nodesOnly=True))
out_sel = sorted(cmds.ls(selection=True))
out_nodes = sorted(cmds.character("hero", q=True, nodesOnly=True))
