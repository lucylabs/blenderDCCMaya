"""nParticles > Soft Body (soft -convert, the menu's default: make soft) of a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Soft Body']}

import maya.cmds as cmds

p = cmds.polyPlane(n="p", sx=2, sy=2)[0]
out_s = cmds.soft(p, convert=True)
out_kids = sorted(cmds.listRelatives(p, children=True))
