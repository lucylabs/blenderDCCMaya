"""Create > Polygon Primitives > Gear (polyGear, menu defaults)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Polygon Primitives/Gear']}

import maya.cmds as cmds

out_res = cmds.polyGear(sides=16, radius=1, internalRadius=0.3, height=1, heightDivisions=10, gearSpacing=0.6,
                        gearOffset=0.2, gearTip=0.5, gearMiddle=1.2, twist=0, taper=1)
