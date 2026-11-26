"""Edit > Delete All by Type > Lattices (DeleteAllLattices)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Lattices']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
lt = cmds.lattice(c, divisions=(2, 2, 2), objectCentered=True)
cmds.move(0, 1, 0, lt[1] + ".pt[1][1][1]", relative=True)
mel.eval("DeleteAllLattices")
out_left = sorted(cmds.ls(dag=True, transforms=True))
