"""UV Editor > Cut/Sew > Create UV Shell (CreateUVShellAlongBorder) from four faces of a sphere."""
PARITY = {'tol': {'uv': 3e-4, 'out': 3e-4}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Create UV Shell'], 'accepted': 'Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)'}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.select(s + ".f[8:11]")
mel.eval("CreateUVShellAlongBorder")
out_shells = cmds.polyEvaluate(s, uvShell=True)
