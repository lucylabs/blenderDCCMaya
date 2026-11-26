"""Deform > Lattice > Remove Lattice Tweaks (lattice -e -removeTweaks) after moving the top lattice points."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Lattice/Remove Lattice Tweaks']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
ffd, lat, base = cmds.lattice(s, divisions=(2, 3, 2), objectCentered=True, n="ffd")
cmds.move(0, 0.6, 0, lat + ".pt[0:1][2][0:1]", r=True)
cmds.lattice(ffd, e=True, removeTweaks=True)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (s, i), world=True) for i in (0, 20, 41)]
