"""Mesh > Smooth Proxy > Remove Subdiv Proxy Mirror (UnmirrorSmoothProxy) of a proxy made with mirror X."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Mesh/Smooth Proxy/Remove Subdiv Proxy Mirror'],
          'limit': 'Smooth Proxy: kit uses a modifier, Maya a second mesh (design decision pending with the user)'}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
cmds.select(b)
mel.eval("SmoothProxy")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
cmds.select(out_t[0])
mel.eval("UnmirrorSmoothProxy")
out_after = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
