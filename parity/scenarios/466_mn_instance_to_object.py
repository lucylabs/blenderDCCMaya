"""Modify > Convert > Instance to Object (ConvertInstanceToObject) on an instanced, moved cube; the original's mesh
is then edited and the converted copy must not follow."""
PARITY = {"tol": {}, "skip": ["uvs"], "accepted": "Shape name: Maya's converted copy keeps the name cShape under c_inst (two shapes of one name; the golden dump keeps only that last cShape), Blender names are unique (c_instShape); our c_instShape is compared as Maya's cShape (Known Blender limit: two meshes can't share a name)", "accepted_skip": {"shape_names": {"c_instShape": "cShape"}}}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="c")[0]
inst = cmds.instance(c, n="c_inst")[0]
cmds.move(3, 0, 0, inst)
cmds.select(inst)
mel.eval("ConvertInstanceToObject")
cmds.move(0, 1, 0, c + ".vtx[0]", r=True)
out_shape_parents = cmds.listRelatives(cmds.listRelatives(inst, shapes=True, fullPath=True)[0], allParents=True)
out_pt = cmds.pointPosition("c_inst.vtx[0]", world=True)
