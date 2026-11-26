"""Deform > Cluster on three vertices of a 2x2 plane, handle moved up 1: deformed points."""
PARITY = {"issues": [129], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=2, h=2, sx=2, sy=2)[0]
out_clu = cmds.cluster(plane + ".vtx[0:2]")
cmds.move(0, 1, 0, out_clu[1], r=True)
out_handle_rp = cmds.xform(out_clu[1], q=True, ws=True, rp=True)
