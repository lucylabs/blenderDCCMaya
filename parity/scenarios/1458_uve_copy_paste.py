"""UV Editor > Edit > Copy / Paste (CopyUVs / PasteUVs = polyClipboard -uv) from one face to another."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Edit/Copy', 'UV Editor/Edit/Paste']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyEditUV(c + ".map[0:3]", pivotU=0.5, pivotV=0.125, angle=90)
cmds.select(c + ".f[0]")
mel.eval("CopyUVs")
cmds.select(c + ".f[1]")
mel.eval("PasteUVs")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
