"""Fluids > Make Collide (MakeFluidCollide): a container, then a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Make Collide']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
f = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]
b = cmds.polyCube(n="box")[0]
cmds.select(f, b)
mel.eval("MakeFluidCollide")
out_g = cmds.ls(type="geoConnector")
out_fl = cmds.ls(type="fluidShape")
out_em = cmds.ls(type="fluidEmitter")
out_res = [cmds.getAttr(f + ".resolution")[0] for f in out_fl]
out_size = [cmds.getAttr(f + ".dimensions")[0] for f in out_fl]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
