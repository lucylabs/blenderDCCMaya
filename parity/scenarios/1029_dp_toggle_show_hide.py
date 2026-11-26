"""Display > Toggle Show/Hide (ToggleVisibilityAndKeepSelection) on a hidden and a shown cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Toggle Show/Hide']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.hide(b)
cmds.select(a, b)
mel.eval("ToggleVisibilityAndKeepSelection")
out_vis = [cmds.getAttr(a + ".visibility"), cmds.getAttr(b + ".visibility")]
