"""Surfaces > Bevel (bevel, defaults) of a NURBS circle."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': "bevel's rows are Maya's offsetCurve refits (as 625: adaptive, not recoverable): the circle's 8 spans become 11 (14 CVs, CVs off the symmetric places by up to 0.0014); ours offsets the opened circle exactly (8 spans). The profile (10 U CVs: front bevel, extrusion, back bevel, Bezier spans at 1/3 steps), names, degree and form match", 'menu': ['Surfaces/Bevel'], 'dump': ['nurbs']}

import maya.cmds as cmds

c = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]
out_n = cmds.bevel(c, ch=True)
