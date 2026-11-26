"""Fields/Solvers > Air (Air) with a cube selected: the field parented to the cube's position."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Air']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.move(2, 1, 0, c)
cmds.select(c)
mel.eval("Air")
out_f = cmds.ls(type="airField")
out_par = cmds.listRelatives(out_f[0], parent=True)
