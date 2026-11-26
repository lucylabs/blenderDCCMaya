"""UV Editor > Modify > Layout (u3dLayout, defaults) after automatic projection of a sphere."""
PARITY = {'tol': {'uv': 0.001}, 'skip': ['uvs'], 'menu': ['UV Editor/Modify/Layout']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=12, sy=8)[0]
cmds.polyAutoProjection(s + ".f[*]")
cmds.u3dLayout(s)
out_shells = cmds.polyEvaluate(s, uvShell=True)
