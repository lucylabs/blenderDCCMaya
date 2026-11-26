"""Key / Control > Select Character Set Node (select the character set) after clearing the selection."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Select Character Set Node', 'Control/Select Character Set Node']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
cmds.character(c, s, name="hero", excludeVisibility=True, excludeScale=True)
cmds.select(clear=True)
cmds.select("hero")
out_sel = cmds.ls(sl=True)
out_type = cmds.nodeType(out_sel[0])
