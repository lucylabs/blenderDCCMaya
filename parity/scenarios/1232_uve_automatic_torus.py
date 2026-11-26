"""UV Editor > Create > Automatic (polyAutoProjection, defaults) on a torus."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Automatic']}

import maya.cmds as cmds

t = cmds.polyTorus(n="ring", sx=12, sy=8)[0]
out_node = cmds.polyAutoProjection(t + ".f[*]")
out_n = cmds.polyEvaluate(t, uvcoord=True)
out_shells = cmds.polyEvaluate(t, uvShell=True)
