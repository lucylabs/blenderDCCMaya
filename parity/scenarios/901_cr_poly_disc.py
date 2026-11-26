"""Create > Polygon Primitives > Polygon Disc (polyDisc -sides 3 -subdivisionMode 4 -subdivisions 3)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Polygon Primitives/Polygon Disc']}

import maya.cmds as cmds

out_res = cmds.polyDisc(sides=3, subdivisionMode=4, subdivisions=3, radius=1)
