"""Display > Transform Display > Selection Handles (ToggleSelectionHandles: toggle) on a selected cube, twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Transform Display/Selection Handles']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("ToggleSelectionHandles")
out_on = cmds.getAttr(b + ".displayHandle")
mel.eval("ToggleSelectionHandles")
out_off = cmds.getAttr(b + ".displayHandle")
