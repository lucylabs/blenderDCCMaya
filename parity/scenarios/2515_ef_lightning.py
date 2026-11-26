"""Effects > Lightning (Lightning, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Lightning'], 'limit': "Maya's Lightning is a Paint Effects rig (a lightning brush stroke on lightningCurve1, its particle, four joints with point constraints, control groups, a point light); Blender has no Paint Effects strokes or brushes to build it from"}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polySphere(n="ballA")[0]
b = cmds.polySphere(n="ballB")[0]
cmds.move(4, 0, 0, b)
cmds.select(a, b)
mel.eval("Lightning")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(type=["particle", "pointEmitter", "field", "nurbsCurve", "flowAffect"])))
