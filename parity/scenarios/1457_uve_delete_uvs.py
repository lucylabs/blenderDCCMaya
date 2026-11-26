"""UV Editor > Edit > Delete (DeleteUVs = polyMapDel) on two cube faces."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Delete']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[0:1]")
mel.eval("DeleteUVs")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
