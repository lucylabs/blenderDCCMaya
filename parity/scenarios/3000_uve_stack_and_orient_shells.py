"""UV Editor > Modify > Stack and Orient Shells (Orient Shells: UVOrientShells, then Stack Shells: texStackShells({})) of a cut plane's two shells, one turned 30 degrees and scaled."""
PARITY = {'tol': {'uv': 0.001, 'out': 0.001}, 'skip': ['uvs'], 'menu': ['UV Editor/Modify/Stack and Orient Shells']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]
cmds.polyProjection(p + ".f[*]", type="Planar", md="y")
cmds.polyMapCut(p + ".e[3]")
sh = cmds.polyListComponentConversion(p + ".f[1]", toUV=True)
cmds.polyEditUV(sh, scaleU=0.5, scaleV=0.8, pivotU=0.75, pivotV=0.5)
cmds.polyEditUV(sh, rotation=True, angle=30, pivotU=0.75, pivotV=0.5)
cmds.select(p + ".map[*]")
try:
    mel.eval("UVOrientShells")
    mel.eval("texStackShells({})")
    out_err = False
except RuntimeError:
    out_err = True
out_uv = [[round(v, 4) for v in cmds.polyEditUV(p + ".map[%d]" % i, q=True)] for i in range(cmds.polyEvaluate(p, uvcoord=True))]
