"""Curves > Cut (CutCurve, defaults: find intersections in 3D, cut all) two crossing curves."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Curves/Cut'], 'dump': ['nurbs']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.curve(n="crvA", d=1, p=[(-2, 0, 0), (2, 0, 0)])
b = cmds.curve(n="crvB", d=1, p=[(0, -2, 0), (0, 2, 0)])
cmds.select(a, b)
mel.eval("CutCurve")
out_curves = sorted(cmds.ls(type="nurbsCurve"))
