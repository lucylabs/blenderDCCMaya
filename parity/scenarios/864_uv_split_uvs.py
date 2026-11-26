"""UV > Split UVs on one inner UV of a plane (cut around the UV)."""
PARITY = {'tol': {'uv': 3e-4, 'out': 3e-4}, 'skip': [], 'menu': ['UV/Split UVs'], 'accepted': 'Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)'}

import maya.cmds as cmds
import maya.mel as mel

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.select(g + ".map[12]")
mel.eval("SplitUV")
out_uv = cmds.polyEvaluate(g, uvcoord=True)
