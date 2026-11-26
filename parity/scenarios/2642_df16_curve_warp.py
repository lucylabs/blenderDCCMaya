"""Deform > Curve Warp (CurveWarp): a cylinder, then a curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Curve Warp'],
          'limit': "as 1704: ring centres on the curve match Maya's (Alignment Auto = the mesh's long axis, low end at "
                   "the start; r16a) to the 0.01-0.016 cm drift of Maya's own arc length, but Blender's Curve modifier "
                   "frames the rings 180 deg rolled about the tangent from Maya's curveWarp (Blender's only roll control "
                   "is the curve's own tilt, which the kit leaves alone; with tilt pi the max difference is 0.016 cm)"}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(n="tube", h=4, sy=8)[0]
c = cmds.curve(n="path", d=3, p=[(0, -2, 0), (1, -1, 0), (1, 1, 0), (0, 2, 0)])
cmds.select(m, c)
mel.eval("CurveWarp")
out_cw = cmds.ls(type="curveWarp")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
