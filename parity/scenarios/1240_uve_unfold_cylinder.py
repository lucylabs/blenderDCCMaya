"""UV Editor > Modify > Unfold (u3dUnfold, defaults) on a cylinder with planar UVs."""
PARITY = {'limit': 'Maya Unfold3D algorithm', 'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Unfold']}

import maya.cmds as cmds

c = cmds.polyCylinder(n="tube", sx=10)[0]
cmds.polyPlanarProjection(c + ".f[*]", md="x")
cmds.u3dUnfold(c)
out_n = cmds.polyEvaluate(c, uvcoord=True)
