"""Create > Polygon Primitives > Super Ellipse (polySuperShape -shape SuperEllipse, 16 x 16)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Polygon Primitives/Super Ellipse']}

import maya.cmds as cmds

out_res = cmds.polySuperShape(radius=1, shape="SuperEllipse", horizontalDivisions=16, verticalDivisions=16, createUV=2, mergeVertices=1)
