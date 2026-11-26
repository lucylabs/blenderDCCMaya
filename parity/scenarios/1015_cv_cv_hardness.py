"""Curves > CV Hardness (hardenPointCurve, full multiplicity) on CV 2 of a 5-CV curve."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/CV Hardness']}

import maya.cmds as cmds

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
out_res = cmds.hardenPointCurve(crv + ".cv[2]", ch=True, rpo=True, multiplicity=-1)
out_spans = cmds.getAttr(crv + ".spans")
