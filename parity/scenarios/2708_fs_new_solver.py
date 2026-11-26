"""Fields/Solvers > Assign Solver > New Solver (assignNSolver "") of a selected cloth."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Assign Solver/New Solver']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval('assignNSolver ""')
out_nu = sorted(cmds.ls(type="nucleus"))
out_c = cmds.listConnections(cs, type="nucleus")
