"""Surfaces > Bevel Plus (bevelPlus, default options) on a circle."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Surfaces/Bevel Plus']}

import maya.cmds as cmds

crv = cmds.circle(n="ring", nr=(0, 1, 0), r=2)[0]
out_res = cmds.bevelPlus(crv, ch=True)
