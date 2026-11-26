"""UV Editor > Modify > Match UVs (MatchUVs, default tolerance) on two near UVs of a cut plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Modify/Match UVs']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=2, sy=1)[0]
cmds.polyMapCut(c + ".e[2]")
cmds.polyEditUV(c + ".map[*]", u=0.0)
n = cmds.polyEvaluate(c, uvcoord=True)
cmds.polyEditUV(c + ".map[%d]" % (n - 1), u=0.003)
cmds.select(c + ".map[*]")
mel.eval("MatchUVs")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
