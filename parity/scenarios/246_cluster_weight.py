"""Cluster with vertex 1's weight set to 0.5 (percent -v 0.5), handle moved up 2."""
PARITY = {"issues": [129], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=2, h=2, sx=2, sy=2)[0]
clu = cmds.cluster(plane + ".vtx[0:2]")
cmds.percent(clu[0], plane + ".vtx[1]", value=0.5)
cmds.move(0, 2, 0, clu[1], r=True)
out_w = cmds.percent(clu[0], plane + ".vtx[1]", q=True, value=True)
