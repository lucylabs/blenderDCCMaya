"""Fields/Solvers > Assign to Selected (AffectSelectedObject): a particle object, then a field."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Assign to Selected']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
f = cmds.gravity(n="grav")[0]
cmds.select(pt, f)
mel.eval("AffectSelectedObject")
out_c = cmds.listConnections(cmds.listRelatives(pt, shapes=True)[0], type="gravityField")
