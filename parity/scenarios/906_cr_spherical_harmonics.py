"""Create > Polygon Primitives > Spherical Harmonics (polySuperShape -shape SphericalHarmonics, 16 x 16)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Polygon Primitives/Spherical Harmonics']}

import maya.cmds as cmds

out_res = cmds.polySuperShape(radius=1, shape="SphericalHarmonics", horizontalDivisions=16, verticalDivisions=16, createUV=2, mergeVertices=1)
