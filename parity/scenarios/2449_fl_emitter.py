"""Fluids > Add/Edit Contents > Emitter (FluidEmitter) in a selected 3D container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add/Edit Contents/Emitter']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
cmds.select(cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True))
mel.eval("FluidEmitter")
out_fl = cmds.ls(type="fluidShape")
out_em = cmds.ls(type="fluidEmitter")
out_res = [cmds.getAttr(f + ".resolution")[0] for f in out_fl]
out_size = [cmds.getAttr(f + ".dimensions")[0] for f in out_fl]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
