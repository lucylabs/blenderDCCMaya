"""Mesh > Smooth Proxy > Subdiv Proxy (SmoothProxy, default options) on a moved 2x2 plane and a rotated three-sided prism: the groups, smooth meshes (Maya's vertex numbering) and history."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth Proxy/Subdiv Proxy']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="sheet", sx=2, sy=2)[0]
cmds.move(2, 1, 0, p)
cy = cmds.polyCylinder(n="prism", sa=3, sh=1, sc=0)[0]
cmds.rotate(0, 30, 15, cy)
cmds.move(-3, 0, 1, cy)
cmds.select(p, cy)
mel.eval("SmoothProxy")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh"))
out_nodes = sorted(cmds.ls(type="polySmoothProxy"))
