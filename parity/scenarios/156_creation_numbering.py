"""Default names after deletes: pCube1..3, delete pCube2, new cube, delete pCube1, new cube."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

out_first = [cmds.polyCube()[0] for _ in range(3)]
cmds.delete("pCube2")
out_after_delete_2 = cmds.polyCube()[0]
cmds.delete("pCube1")
out_after_delete_1 = cmds.polyCube()[0]
out_nodes = cmds.polyCube()
