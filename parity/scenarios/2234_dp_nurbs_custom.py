"""Display > NURBS > Custom (displaySmoothness -divisionsU 2 -divisionsV 2 -pointsWire 8 -pointsShaded 2)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Custom']}

import maya.cmds as cmds

s = cmds.sphere(n="ns")[0]
ns = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
cmds.displaySmoothness(divisionsU=2, divisionsV=2, pointsWire=8, pointsShaded=2)
out_s = [cmds.displaySmoothness(s, q=True, **{k: True}) for k in ("divisionsU", "divisionsV", "pointsWire", "pointsShaded")]
