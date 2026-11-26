"""UV Editor > Modify > Orient Shells (UVOrientShells) on all UVs of an auto-projected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Modify/Orient Shells']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyAutoProjection(a)
cmds.select(a + ".map[*]")
mel.eval("UVOrientShells")
out_uv = [cmds.polyEditUV(a + ".map[%d]" % i, q=True) for i in (0, 20, 40)]
