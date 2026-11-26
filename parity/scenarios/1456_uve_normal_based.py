"""UV Editor > Create > Normal-based (UVNormalBasedProjection) on two adjacent cube faces."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Normal-based', 'UV/Normal-Based']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[0:1]")
mel.eval("UVNormalBasedProjection")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
