"""curveOnSurface (degree 3, 4 UV points) on a default NURBS plane: CV count, arc length."""
PARITY = {"issues": [114], "tol": {"out": 1e-2}, "dump": ["nurbs"],
          "accepted": "Parent only: Maya puts the curve-on-surface under the surface shape (plShape->curve1); a Blender "
                      "object can only be parented to an object, so ours sits under the transform pl. The CVs (world "
                      "positions of the UV CVs on the plane), span count and arc length are compared and match",
          "accepted_skip": {"parents": {"curve1": ["pl", "plShape"]}}}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=10, n='pl')[0]
out_cos = cmds.curveOnSurface(p, d=3, uv=[(0.1, 0.1), (0.3, 0.6), (0.6, 0.4), (0.9, 0.9)])
out_count = cmds.getAttr(out_cos + '.spans')
out_len = cmds.arclen(out_cos)
