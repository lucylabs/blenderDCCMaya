"""Modify > Make Live on a NURBS plane, then Make Live with nothing selected (clears it)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Make Live']}

import maya.cmds as cmds

p = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4)[0]
cmds.makeLive(p)
out_live = cmds.makeLive(q=True)
cmds.makeLive(none=True)
out_none = cmds.makeLive(q=True)
