"""UV Editor > Modify > Cycle (polyRotateUVsByVertex) on one cube face."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Cycle']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c + ".f[1]")
mel.eval("polyRotateUVsByVertex")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
