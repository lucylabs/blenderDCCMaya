"""Fluids > Add/Edit Contents > Emit from Object (EmitFluidFromObject): a sphere, then the container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add/Edit Contents/Emit from Object']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
f = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]
s = cmds.polySphere(n="ball", r=0.5)[0]
cmds.select(s, f)
mel.eval("EmitFluidFromObject")
out_fl = cmds.ls(type="fluidShape")
out_em = cmds.ls(type="fluidEmitter")
out_res = [cmds.getAttr(f + ".resolution")[0] for f in out_fl]
out_size = [cmds.getAttr(f + ".dimensions")[0] for f in out_fl]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
