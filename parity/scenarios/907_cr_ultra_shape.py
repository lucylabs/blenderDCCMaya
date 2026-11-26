"""Create > Polygon Primitives > Ultra Shape (polySuperShape -shape UltraShape, 16 x 16)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Polygon Primitives/Ultra Shape']}

import maya.cmds as cmds

out_res = cmds.polySuperShape(radius=1, shape="UltraShape", horizontalDivisions=16, verticalDivisions=16, createUV=2, mergeVertices=1)
