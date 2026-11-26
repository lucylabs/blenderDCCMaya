"""UV > Layout (u3dLayout, menu defaults) on a cube after an automatic projection."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "issues": [486, 150], "tol": {"uv": 1e-3}}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyAutoProjection(cube + ".f[*]", ch=1)
out_node = cmds.u3dLayout(cube, res=256, scl=1, spc=0.0078125, mar=0.0078125, box=(0, 1, 0, 1))
