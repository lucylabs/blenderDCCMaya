"""Deform > Sculpt (sculpt -mode stretch -maxDisplacement 0.5) on a sphere, sculptor moved."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Deform/Sculpt'], 'limit': "Maya's Sculpt stretch mapping is not identified (probes/p54, p60, a62, a63, see 473_mn_sculpt): here too every one of the 86 sphere points lands at exactly radius + maxDisplacement (1.5) from the moved sculptor's centre, even points on the far side (vertex 29 (-0.92, -0.38, 0) -> (1.06, -1.39, 0)); no ray / sphere-intersection model fits the x part"}

import maya.cmds as cmds

b = cmds.polySphere(sx=12, sy=8, n="ball")[0]
sc = cmds.sculpt(b, mode="stretch", maxDisplacement=0.5)
cmds.move(0.5, 0, 0, sc[1])
