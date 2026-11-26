"""Curves > Align (alignCurve, defaults: positional continuity, both modified) two open curves."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Curves/Align'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.curve(n="crvA", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
b = cmds.curve(n="crvB", d=3, p=[(5, 2, 0), (6, 1, 0), (7, 2, 0), (8, 0, 0)])
out_node = cmds.alignCurve(a, b, ch=True, replaceOriginal=True)
