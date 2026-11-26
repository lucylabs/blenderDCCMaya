"""Create > Measure Tools > Distance Tool (distanceDimension) between (0,0,0) and (3,4,0)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Measure Tools/Distance Tool']}

import maya.cmds as cmds

out_dd = cmds.distanceDimension(sp=(0, 0, 0), ep=(3, 4, 0))
out_dist = cmds.getAttr(out_dd + ".distance")
