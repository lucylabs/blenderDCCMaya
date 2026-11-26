"""Edit Mesh > Extrude (polyExtrudeVertex -width 0.5 -length 1 -divisions 2) on a plane vertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude'], 'limit': "Maya's polyExtrudeVertex -divisions 2 ids on an inner vertex: same shape and faces, but Maya numbers the upper ring 29-32 (-x, +z, +x, -z) where the kit has (+z, -x, -z, +x), keeps the four cap triangles in the old face slots 5 6 9 10 and appends the side faces interleaved with the split neighbours; the kit's id rule (33_extrude_vertex, divisions 1 on a cube corner) is not Maya's walk for more divisions, which one sample doesn't pin down"}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polyExtrudeVertex(p + ".vtx[12]", width=0.5, length=1, divisions=2)
