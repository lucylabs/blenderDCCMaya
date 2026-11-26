"""UV Editor > Modify > Straighten Shell (texStraightenShell) on a sheared plane."""
PARITY = {'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Straighten Shell']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.polyEditUV(c + ".map[4:7]", u=0.05)
cmds.select(c + ".map[*]")
mel.eval("texStraightenShell")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
