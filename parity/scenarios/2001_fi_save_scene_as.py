"""File > Save Scene As (file -rename, file -save -type mayaAscii): the scene's new short name."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Save Scene As...']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
cmds.polyCube(n="box")
cmds.file(rename=os.path.join(D, "fi_save_as.ma"))
cmds.file(save=True, type="mayaAscii", force=True)
out_name = os.path.splitext(cmds.file(q=True, shortName=True, sceneName=True))[0]
out_mod = cmds.file(q=True, modified=True)
