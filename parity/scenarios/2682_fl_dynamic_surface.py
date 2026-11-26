"""Fluids > Add Dynamic Locator > Dynamic Surface (AddDynamicBuoy) on a selected ocean."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add Dynamic Locator/Dynamic Surface']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateOcean")
op = [t for t in cmds.ls(transforms=True) if t.startswith("oceanPlane")][0]
cmds.select(op)
mel.eval("AddDynamicBuoy")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_fl = cmds.ls(type="fluidShape")
