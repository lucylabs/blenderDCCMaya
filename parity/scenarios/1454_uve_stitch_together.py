"""UV Editor > Cut/Sew > Stitch Together (StitchTogether) on a cut plane edge."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Stitch Together']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=2, sy=1)[0]
cmds.polyMapCut(c + ".e[2]")
cmds.polyEditUV(c + ".f[1]", u=0.3)
cmds.select(c + ".e[2]")
mel.eval("StitchTogether")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
