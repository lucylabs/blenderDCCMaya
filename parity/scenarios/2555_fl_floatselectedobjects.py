"""Fluids > Create Boat > Float Selected Object(s) (FloatSelectedObjects) on an ocean."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Create Boat/Float Selected Object(s)']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateOcean")
os_ = cmds.ls(type="oceanShader")[0]
op = [t for t in cmds.ls(transforms=True) if t.startswith("oceanPlane")][0]
b = cmds.polyCube(n="boat")[0]
cmds.select(b, op)
mel.eval("FloatSelectedObjects")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_loc = sorted(cmds.ls(type="locator"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True) if not n.endswith(("Shape", "ShapeOrig")) or True) - {"camera"})
