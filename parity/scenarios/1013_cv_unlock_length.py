"""Curves > Unlock Length (UnlockCurveLength) after Lock Length, then a CV moved."""
PARITY = {'tol': {'pos': 0.001, 'out': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Unlock Length']}

import maya.cmds as cmds
import maya.mel as mel

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
cmds.select(crv)
mel.eval("LockCurveLength")
mel.eval("UnlockCurveLength")
cmds.move(0, 3, 0, crv + ".cv[4]", relative=True)
out_len = cmds.arclen(crv)
