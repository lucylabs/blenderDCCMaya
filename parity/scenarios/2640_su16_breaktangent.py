"""Surfaces > Surface Editing > Break Tangent (BreakTangent) at the isoparm u[0.5] of a NURBS plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Surfaces/Surface Editing/Break Tangent']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.nurbsPlane(n="surf", w=2, u=2, v=2)[0]
cmds.select(s + ".u[0.5]")
mel.eval("BreakTangent")
out_sp = (cmds.getAttr(s + ".spansU"), cmds.getAttr(s + ".spansV"))
out_cvn = len(cmds.ls(s + ".cv[*][*]", flatten=True))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
