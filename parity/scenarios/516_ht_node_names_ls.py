"""Hypershade naming: two of each texture / utility (checker, ramp, multiplyDivide, condition), ls -textures, ls -type,
nodeType."""
PARITY = {"issues": [25, 122], "tol": {}}

import maya.cmds as cmds

names = []
for t, kind in (("checker", "tex"), ("ramp", "tex"), ("multiplyDivide", "util"), ("condition", "util")):
    for _ in range(2):
        if kind == "tex":
            names.append(cmds.shadingNode(t, asTexture=True))
        else:
            names.append(cmds.shadingNode(t, asUtility=True))
out_names = names
out_textures = sorted(cmds.ls(textures=True))
out_md = sorted(cmds.ls(type="multiplyDivide"))
out_types = [cmds.nodeType(n) for n in names]
