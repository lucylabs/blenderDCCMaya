"""UV Editor > Modify > Distribute UVs (DistributeUVs, default options) on a plane row."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Distribute UVs']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
cmds.polyEditUV(c + ".map[1]", u=0.08)
cmds.polyEditUV(c + ".map[2]", u=0.05)
cmds.select(c + ".map[0:4]")
mel.eval("DistributeUVs")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
