"""Display > Show > All Components (ShowAllPolyComponents) after hiding two faces of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/All Components']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.polyHide(b + ".f[0:1]") if hasattr(cmds, "polyHide") else None
cmds.select(b)
mel.eval("ShowAllPolyComponents")
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
