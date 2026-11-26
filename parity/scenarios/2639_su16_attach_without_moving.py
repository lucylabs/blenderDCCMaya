"""Surfaces > Attach Without Moving (AttachSurfaceWithoutMoving) of two plane edge isoparms."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Attach Without Moving']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.nurbsPlane(n="surfA", w=2, u=2, v=2)[0]
b = cmds.nurbsPlane(n="surfB", w=2, u=2, v=2)[0]
cmds.move(2.5, 0, 0, b)
cmds.select(a + ".u[1]", b + ".u[0]")
mel.eval("AttachSurfaceWithoutMoving")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_ns = len(cmds.ls(type="nurbsSurface"))
