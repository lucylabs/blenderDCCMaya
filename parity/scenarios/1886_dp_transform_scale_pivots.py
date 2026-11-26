"""Display > Transform Display > Scale Pivots (ToggleScalePivots: toggle) on a selected cube, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Transform Display/Scale Pivots']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("ToggleScalePivots")
out_on = cmds.getAttr(b + ".displayScalePivot")
mel.eval("ToggleScalePivots")
out_off = cmds.getAttr(b + ".displayScalePivot")
