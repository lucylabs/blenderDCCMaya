"""UV Editor > Modify > Snap and Stack (texSnapStackShells) of the two shells of a cut plane."""
PARITY = {'tol': {'uv': 0.001, 'out': 0.001}, 'skip': ['uvs'], 'menu': ['UV Editor/Modify/Snap and Stack']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]
cmds.polyProjection(p + ".f[*]", type="Planar", md="y")
cmds.polyMapCut(p + ".e[1]")
cmds.select(p + ".map[*]")
mel.eval("texSnapStackShells")
out_uv = [[round(v, 4) for v in cmds.polyEditUV(p + ".map[%d]" % i, q=True)] for i in range(cmds.polyEvaluate(p, uvcoord=True))]
