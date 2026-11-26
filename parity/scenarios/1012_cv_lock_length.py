"""Curves > Lock Length (LockCurveLength) then a CV moved: arc length kept."""
PARITY = {'tol': {'pos': 0.001, 'out': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Lock Length']}

import maya.cmds as cmds
import maya.mel as mel

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
len0 = cmds.arclen(crv)
cmds.select(crv)
mel.eval("LockCurveLength")
cmds.move(0, 3, 0, crv + ".cv[4]", relative=True)
out_len = [len0, cmds.arclen(crv)]
