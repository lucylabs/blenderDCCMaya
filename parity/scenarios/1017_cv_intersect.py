"""Curves > Intersect (curveIntersect) of two crossing curves: parameters."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Curves/Intersect']}

import maya.cmds as cmds

a = cmds.curve(n="a", d=1, p=[(0, 0, 0), (4, 0, 0)])
b = cmds.curve(n="b", d=1, p=[(1, -1, 0), (1, 1, 0)])
out_res = cmds.curveIntersect(a, b, useDirection=False)
