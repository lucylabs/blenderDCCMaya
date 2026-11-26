"""File > Set Project (workspace -openWorkspace) on a new project folder: the workspace root."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Set Project...']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
P = os.path.join(D, "proj_a")
os.makedirs(P, exist_ok=True)
old = cmds.workspace(q=True, rootDirectory=True)
cmds.workspace(P, newWorkspace=True)
cmds.workspace(saveWorkspace=True)
cmds.workspace(P, openWorkspace=True)
out_rd = cmds.workspace(q=True, rootDirectory=True).rstrip("/").rsplit("/", 1)[-1]
cmds.workspace(old, openWorkspace=True)
