"""Effects > Flow > Delete Selected Flow (DeleteSurfaceFlow) of a selected surface flow."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Flow/Delete Selected Flow']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.nurbsPlane(n="surf", w=4, u=4, v=4)[0]
cmds.select(s)
mel.eval("CreateSurfaceFlow") if mel.eval('exists "CreateSurfaceFlow"') else None
g = [t for t in cmds.ls(transforms=True) if "Flow" in t or "flow" in t]
cmds.select(g[:1])
mel.eval("DeleteSurfaceFlow")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
