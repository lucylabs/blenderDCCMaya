"""Trax Editor > Create > Expression Clip (CreateExpressionClip, default options) of an expression-driven cube in a character."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Expression Clip']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.expression(s="box.translateX = frame * 0.5", n="ex")
ch = cmds.character(c + ".translateX", n="char1")
cmds.select(c)
mel.eval("CreateExpressionClip")
out_all = cmds.clip(q=True, allClips=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
