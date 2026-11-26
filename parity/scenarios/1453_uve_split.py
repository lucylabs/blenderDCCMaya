"""UV Editor > Cut/Sew > Split (SplitUV) on the shared UV of a plane's middle."""
PARITY = {'tol': {'uv': 3e-4, 'out': 3e-4}, 'skip': [], 'menu': ['UV Editor/Cut/Sew/Split'], 'accepted': 'Kit nudges cut UVs apart by 2e-4 so Blender UV tools see separate islands (decision 2026-11-24)'}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyPlane(n="box", sx=2, sy=2)[0]
cmds.select(c + ".map[4]")
mel.eval("SplitUV")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
