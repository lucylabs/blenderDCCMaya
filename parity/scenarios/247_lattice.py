"""Deform > Lattice (lattice -dv 2 3 2 -oc) on a subdivided cube, one lattice point moved: names, divisions, points."""
PARITY = {"issues": [95, 227, 274], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube(sx=2, sy=2, sz=2)[0]
out_lat = cmds.lattice(cube, divisions=(2, 3, 2), objectCentered=True)
out_div = [cmds.getAttr(out_lat[1] + "." + a) for a in ("sDivisions", "tDivisions", "uDivisions")]
cmds.move(0, 1, 0, out_lat[1] + ".pt[1][2][1]", r=True)
