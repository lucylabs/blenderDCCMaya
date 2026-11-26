"""UV Editor > Modify > Linear Align (texLinearAlignUVs) on a jittered row of plane UVs."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Linear Align']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[1]", v=0.05)
cmds.polyEditUV(c + ".map[3]", v=-0.04)
cmds.select(c + ".map[0:4]")
mel.eval("texLinearAlignUVs")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
