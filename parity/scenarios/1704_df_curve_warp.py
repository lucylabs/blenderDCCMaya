"""Deform > Curve Warp (CurveWarp: createCurveWarp) of a cylinder along a selected curve."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/Curve Warp'],
          'limit': "Maya's curveWarp mapping is its own: GUI Maya puts each ring's centre on the curve by arc length but "
                   "lays the ring along the tangent (world z offset -> -tangent, y -> +z), and its arc length drifts "
                   "0.012-0.02 cm from the exact one (fit of all 140 golden points, r9); the kit's curveWarp is "
                   "Blender's Curve modifier (rings in the normal plane, exact length): node, history, ls -type and "
                   "selection match"}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(n="tube", h=6, sy=6, r=0.5)[0]
cmds.rotate(0, 0, 90, m)
crv = cmds.curve(n="path", d=3, p=[(-3, 0, 0), (-1, 1, 0), (1, 1, 0), (3, 0, 0)])
cmds.select(m, crv)
mel.eval("CurveWarp")
out_def = cmds.ls(type="curveWarp")
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (m, i), world=True) for i in (0, 20, 40)]
