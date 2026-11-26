"""Display > Transform Display > Rotate Pivots (ToggleRotationPivots: toggle) on a selected cube, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Transform Display/Rotate Pivots']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("ToggleRotationPivots")
out_on = cmds.getAttr(b + ".displayRotatePivot")
mel.eval("ToggleRotationPivots")
out_off = cmds.getAttr(b + ".displayRotatePivot")
