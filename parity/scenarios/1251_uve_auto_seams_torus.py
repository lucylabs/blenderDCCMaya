"""UV Editor > Cut/Sew > Auto Seams (u3dAutoSeam -s 0 -p 1) on a torus."""
PARITY = {'limit': 'Maya Unfold3D auto-seam optimiser: on a torus already one UV disk it still cuts relief seams (probes/p49: 12x8 half ring 2 + 2 section edges, 20x20 half ring 5 + 5, 8x6 the other half ring + 1, sewn 12x8 a full ring + half ring + 2); its cost function is not public', 'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/Cut/Sew/Auto Seams']}

import maya.cmds as cmds

t = cmds.polyTorus(n="ring", sx=12, sy=8)[0]
cmds.u3dAutoSeam(t, s=0, p=1)
out_shells = cmds.polyEvaluate(t, uvShell=True)
