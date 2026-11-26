"""UV > Normalize (polyNormalizeUV, each face separately off, keep aspect) on a planar-mapped 2x1 plane."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=4, h=2, sx=2, sy=1)[0]
cmds.polyPlanarProjection(plane + ".f[*]", md="y", ch=1)
out_node = cmds.polyNormalizeUV(plane, normalizeType=1, preserveAspectRatio=True, ch=1)
