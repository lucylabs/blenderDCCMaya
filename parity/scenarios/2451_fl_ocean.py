"""Fluids > Ocean (CreateOcean, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Ocean']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateOcean")
out_os = cmds.ls(type="oceanShader")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
