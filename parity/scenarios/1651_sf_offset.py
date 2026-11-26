"""Surfaces > Offset (offsetSurface -distance 1) of a NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': "offsetSurface = Maya's surface-fit refit of the offset: on the radius-2 sphere its CVs are not symmetric (row u2: z -1.84191 / +1.84171, poles at x -2.99907 with 0.0014 off the axis), so its sample / knot rule isn't the input's Greville points; ours interpolates the offset points at the input's Greville parameters (same degree, spans, form, CV counts; CVs within 0.0103 cm)", 'menu': ['Surfaces/Offset'], 'dump': ['nurbs']}

import maya.cmds as cmds

s = cmds.sphere(n="ball", r=2)[0]
out_n = cmds.offsetSurface(s, distance=1, ch=True)
