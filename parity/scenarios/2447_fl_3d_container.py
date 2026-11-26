"""Fluids > 3D Container (Create3DContainer, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/3D Container']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
out_fl = cmds.ls(type="fluidShape")
out_em = cmds.ls(type="fluidEmitter")
out_res = [cmds.getAttr(f + ".resolution")[0] for f in out_fl]
out_size = [cmds.getAttr(f + ".dimensions")[0] for f in out_fl]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
