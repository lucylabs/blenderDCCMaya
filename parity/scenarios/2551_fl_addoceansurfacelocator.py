"""Fluids > Add Dynamic Locator > Surface (AddOceanSurfaceLocator) on an ocean."""
PARITY = {'limit': "the ocean shader's wave height (Maya's locator sits on the wave at -0.187 at frame 1, its expression samples the ocean's displacement): the kit has no ocean waves; names, types, other transforms and selection match", 'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add Dynamic Locator/Surface']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateOcean")
os_ = cmds.ls(type="oceanShader")[0]
op = [t for t in cmds.ls(transforms=True) if t.startswith("oceanPlane")][0]
cmds.select(op)
mel.eval("AddOceanSurfaceLocator")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_loc = sorted(cmds.ls(type="locator"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True) if not n.endswith(("Shape", "ShapeOrig")) or True) - {"camera"})
