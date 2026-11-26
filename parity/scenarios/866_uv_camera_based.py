"""UV > Camera-based (polyProjection -type Planar -md p from the front camera) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV/Camera-based']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyProjection(c + ".f[*]", type="Planar", ibd=True, md="z")
out_uv = cmds.polyEvaluate(c, uvcoord=True)
