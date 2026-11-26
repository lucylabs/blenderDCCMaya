"""Effects > Flow > Create Surface Flow (SurfaceFlow, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Flow/Create Surface Flow'], 'limit': "Maya's Surface Flow is a MEL-built particle rig (an emitter, particle1 driven by per-particle expressions, lofted flow manipulator surfaces, ramp resolution planes, about 70 nodes); Blender particles have no per-particle expressions or flow manipulators"}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.nurbsPlane(n="sheet", w=4)[0]
cmds.select(s)
mel.eval("SurfaceFlow")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(type=["particle", "pointEmitter", "field", "nurbsCurve", "flowAffect"])))
