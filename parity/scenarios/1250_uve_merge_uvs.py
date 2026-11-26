"""UV Editor > Cut/Sew > Merge (polyMergeUV -distance 0.01) on a cut cylinder seam."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Merge']}

import maya.cmds as cmds

c = cmds.polyCylinder(n="tube", sx=8, sy=1)[0]
cmds.polyPlanarProjection(c + ".f[*]", md="z")
out_node = cmds.polyMergeUV(c + ".map[*]", distance=0.01)
out_n = cmds.polyEvaluate(c, uvcoord=True)
