"""UV Editor > Modify > Straighten UVs (UVStraighten, default options) on a jittered plane."""
PARITY = {'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Straighten UVs']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=3, sy=3)[0]
cmds.polyEditUV(c + ".map[5]", u=0.02, v=0.03)
cmds.polyEditUV(c + ".map[10]", u=-0.02, v=0.01)
cmds.select(c + ".map[*]")
mel.eval("UVStraighten")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
