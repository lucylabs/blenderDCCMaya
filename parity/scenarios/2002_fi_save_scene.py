"""File > Save Scene (file -save) of a named scene after a change: no unsaved changes left."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Save Scene']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
b = cmds.polyCube(n="box")[0]
cmds.file(rename=os.path.join(D, "fi_save.ma"))
cmds.file(save=True, type="mayaAscii", force=True)
cmds.move(2, 0, 0, b)
out_before = cmds.file(q=True, modified=True)
cmds.file(save=True, force=True)
out_after = cmds.file(q=True, modified=True)
