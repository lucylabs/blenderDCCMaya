"""Display > Heads Up Display > Origin Axis (ToggleOriginAxis: toggleAxis -origin), twice."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Heads Up Display/Origin Axis']}

import maya.cmds as cmds
import maya.mel as mel

b0 = cmds.toggleAxis(q=True, origin=True)
mel.eval("ToggleOriginAxis")
out_on = cmds.toggleAxis(q=True, origin=True)
mel.eval("ToggleOriginAxis")
out_back = cmds.toggleAxis(q=True, origin=True)
out_b0 = b0
