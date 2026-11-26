"""Deform > Prune Membership > Lattice (lattice -e -pr) on a cube's lattice, then a lattice point moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Prune Membership/Lattice']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
ffd, lat, base = cmds.lattice(c, divisions=(2, 2, 2))
cmds.lattice(ffd, e=True, pr=True)
cmds.move(0, 0.5, 0, lat + ".pt[1][1][1]", r=True)
out_n = cmds.polyEvaluate(c, v=True)
