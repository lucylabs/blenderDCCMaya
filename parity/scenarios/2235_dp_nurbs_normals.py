"""Display > NURBS > Normals (Shaded Mode) (toggle -normal -state on) on a selected NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Normals (Shaded Mode)']}

import maya.cmds as cmds

s = cmds.sphere(n="ns")[0]
ns = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
cmds.toggle(s, normal=True, state=True)
out_v = cmds.toggle(s, q=True, normal=True)
