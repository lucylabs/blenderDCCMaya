"""Create > Polygon Primitives > Polygon Disc (polyDisc -sides 6 -subdivisionMode 0, radius 2)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Polygon Primitives/Polygon Disc']}

import maya.cmds as cmds

out_res = cmds.polyDisc(sides=6, subdivisionMode=0, subdivisions=2, radius=2)
