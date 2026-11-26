"""Edit > Duplicate Special instance (cmds.instance), move it, then move a vertex of the original: the instance follows."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
inst = cmds.instance(cube)[0]
out_inst = inst
cmds.move(3, 0, 0, inst)
cmds.move(0, 1, 0, cube + ".vtx[3]", r=True)
out_inst_vtx = cmds.pointPosition(inst + ".vtx[3]", world=True)
out_shapes = cmds.listRelatives(inst, shapes=True)
