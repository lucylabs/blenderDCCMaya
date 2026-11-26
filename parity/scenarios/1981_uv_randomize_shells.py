"""UV Editor > Modify > Randomize Shells (RandomizeShells) on all UVs of an auto-projected sphere."""
PARITY = {'limit': "Maya's random numbers: Randomize Shells moves each shell by a random offset (history polyTweakUV1 and the untouched UV count match; the kit's generator is not Maya's)", 'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Modify/Randomize Shells']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyAutoProjection(a)
cmds.select(a + ".map[*]")
mel.eval("RandomizeShells")
out_uv = [cmds.polyEditUV(a + ".map[%d]" % i, q=True) for i in (0, 20, 40)]
