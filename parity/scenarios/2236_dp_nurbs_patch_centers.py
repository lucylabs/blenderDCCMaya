"""Display > NURBS > Patch Centers (toggle -surfaceFace -state on) on a selected NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/NURBS/Patch Centers']}

import maya.cmds as cmds

s = cmds.sphere(n="ns")[0]
ns = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
cmds.toggle(s, surfaceFace=True, state=True)
out_v = cmds.toggle(s, q=True, surfaceFace=True)
