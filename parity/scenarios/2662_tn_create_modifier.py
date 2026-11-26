"""Toon > Create Modifier (CreateLineModifier) with nothing selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Create Modifier']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("CreateLineModifier")
out_lm = cmds.ls(type="lineModifier")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
