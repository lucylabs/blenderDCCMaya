"""xgmCreateSplineDescription without -createDefaultHair: an empty description (0 splines) with its base / scale / sculpt nodes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Create Interactive Groom Splines'], 'dump': ['xgen']}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=1.0, length=2.0)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
