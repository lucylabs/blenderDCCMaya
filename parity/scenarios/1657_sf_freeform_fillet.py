"""Surfaces > Surface Fillet > Freeform Fillet (freeFormFillet) between isoparms of two planes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': "freeFormFillet's cross profile is not derivable from one recording: for a point-symmetric pair of edges (2, 0) -> (4, 2) Maya's middle CV is (3.3, 1.5) and the tangent CVs 0.4 from the edges, and no two-span cubic with symmetric shape has those CVs (probed: knot 0.3-0.7); ours is symmetric (middle CV halfway, tangents depth x gap / 3). Names, degrees, spans, edges and V CVs match", 'menu': ['Surfaces/Surface Fillet/Freeform Fillet'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
b = cmds.nurbsPlane(n="srfB", ax=(0, 1, 0), w=4, u=2, v=2)[0]
cmds.move(6, 2, 0, b)
out_n = cmds.freeFormFillet(a + ".u[1]", b + ".u[0]", ch=True)
