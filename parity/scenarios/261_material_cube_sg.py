"""polyCube: the shape's shading engine connections (initialShadingGroup) and its material."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
shape = cmds.listRelatives(cube, shapes=True)[0]
out_sgs = sorted(set(cmds.listConnections(shape, type="shadingEngine") or []))
out_shader = cmds.listConnections(out_sgs[0] + ".surfaceShader") if out_sgs else None
