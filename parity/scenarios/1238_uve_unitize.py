"""UV Editor > Modify > Unitize (polyForceUV -unitize) on a sphere's faces."""
PARITY = {'tol': {'uv': 1.5e-3}, 'skip': [], 'menu': ['UV Editor/Modify/Unitize'], 'accepted': "Kit's Unitize nudges each further UV of one vertex that lands on the same square corner 2e-4 towards its face's middle (Blender joins equal UVs of a vertex; 8 pole triangles step up to 7 x 2e-4), like the Cut nudge (decision 2026-11-24)"}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyForceUV(s + ".f[*]", unitize=True)
out_n = cmds.polyEvaluate(s, uvcoord=True)
