"""Create > Polygon Primitives > Soccer Ball (polyPrimitive -polyType 0, radius 1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Polygon Primitives/Soccer Ball']}

import maya.cmds as cmds

out_res = cmds.polyPrimitive(r=1, l=0.4036, ax=(0, 1, 0), polyType=0, cuv=4, ch=True)
