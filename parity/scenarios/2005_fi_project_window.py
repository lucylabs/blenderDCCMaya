"""File > Project Window (workspace -fileRule) setting the images and scenes folders of the project."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Project Window']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
P = os.path.join(D, "proj_b")
os.makedirs(P, exist_ok=True)
old = cmds.workspace(q=True, rootDirectory=True)
cmds.workspace(P, newWorkspace=True)
cmds.workspace(P, openWorkspace=True)
cmds.workspace(fileRule=["images", "renders"])
cmds.workspace(fileRule=["scene", "maya_scenes"])
out_img = cmds.workspace(fileRuleEntry="images")
out_scn = cmds.workspace(fileRuleEntry="scene")
cmds.workspace(old, openWorkspace=True)
