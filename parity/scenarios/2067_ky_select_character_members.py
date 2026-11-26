"""Key / Control > Select Character Set Members (select the set's member objects)."""
PARITY = {'tol': {}, 'skip': ['uvs', 'selection'], 'accepted': "selection order: Maya's order of a character's member nodes isn't stable (817, the same script, recorded ['ball', 'box'], this one ['box', 'ball']); out_sel (sorted) is compared", 'menu': ['Key/Select Character Set Members', 'Control/Select Character Set Members']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
cmds.character(c, s, name="hero", excludeVisibility=True, excludeScale=True)
cmds.select(clear=True)
cmds.select(cmds.character("hero", q=True, nodesOnly=True))
out_sel = sorted(cmds.ls(sl=True))
