"""UV > Cylindrical (polyCylindricalProjection) on every face of a default cylinder."""
PARITY = {"issues": [442], "tol": {}, "accepted": "Cap faces' u not compared: Maya puts each cap's corner u in a period-2 window picked from atan2 of the cap centre minus the projection centre, the float32 bbox centre (-1.19e-7, 0, -1.79e-7), i.e. rounding noise; the cap u values agree modulo 2 and the side faces exactly", "accepted_skip": {"face_uvs": {"pCylinderShape1": [20, 21]}}}

import maya.cmds as cmds

cyl = cmds.polyCylinder()[0]
out_node = cmds.polyCylindricalProjection(cyl + ".f[*]", ch=1)
