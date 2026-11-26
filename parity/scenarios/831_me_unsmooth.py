"""Mesh > Unsmooth (polyUnsmooth -divisionLevels 1) on a cube smoothed once: back to 8 vertices."""
PARITY = {'limit': "same 8 points, 6 faces and 12 edges as Maya; only the numbering differs. probes/p55: Maya's polyUnsmooth keeps a 2x2 plane's face order but scrambles closed meshes (cube faces in old order 5,2,3,0,1,4, a 5-sided cylinder 3,4,6,2,5,0,1) with start corners that follow no face-point, corner-walk, swap-remove or edge-discovery order tested (scratch simulations in round 8); the kit numbers faces by their first quad", 'tol': {}, 'skip': [], 'menu': ['Mesh/Unsmooth']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polySmooth(c)
out_node = cmds.polyUnsmooth(c, divisionLevels=1)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
