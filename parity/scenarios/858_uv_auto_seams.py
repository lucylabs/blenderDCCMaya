"""UV > Auto Seams (u3dAutoSeam -splitShells 0 -projectionMethod 1) on a sphere: UV count."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV/Auto Seams']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=12, sy=8)[0]
cmds.u3dAutoSeam(s, s=0, p=1)
out_uv = cmds.polyEvaluate(s, uvcoord=True)
