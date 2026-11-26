"""UV Editor > Cut/Sew > Sew (polyMapSew) the seam edge of a cylinder."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Sew']}

import maya.cmds as cmds

c = cmds.polyCylinder(n="tube", sx=8, sy=1)[0]
out_node = cmds.polyMapSew(c + ".e[16]")
out_n = cmds.polyEvaluate(c, uvcoord=True)
