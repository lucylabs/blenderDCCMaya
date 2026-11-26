"""Curves > Scale Curvature (ScaleCurvature, default options) on a 5-CV curve: CV positions."""
PARITY = {'tol': {'pos': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Scale Curvature']}

import maya.cmds as cmds
import maya.mel as mel

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
cmds.select(crv)
mel.eval("ScaleCurvature")
