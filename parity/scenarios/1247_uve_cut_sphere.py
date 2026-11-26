"""UV Editor > Cut/Sew > Cut (polyMapCut) on a sphere's equator edges."""
PARITY = {'tol': {'uv': 3e-4, 'out': 3e-4}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Cut'], 'accepted': 'Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)'}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
out_node = cmds.polyMapCut(s + ".e[24:31]")
out_shells = cmds.polyEvaluate(s, uvShell=True)
