"""UV Editor > Create > Cylindrical (polyCylindricalProjection) on a cylinder."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Cylindrical', 'UV/Cylindrical'], 'accepted': "Cap faces' u (and so the UV count) not compared, as in 94: Maya puts each cap's corner u in a period-2 window picked from float32 rounding noise of the projection centre; the cap u values agree modulo 2 and the side faces exactly", 'accepted_skip': {'face_uvs': {'tubeShape': [12, 13]}, 'outputs': ['out_n']}}

import maya.cmds as cmds

c = cmds.polyCylinder(n="tube", sx=12)[0]
out_node = cmds.polyCylindricalProjection(c + ".f[*]")
out_n = cmds.polyEvaluate(c, uvcoord=True)
