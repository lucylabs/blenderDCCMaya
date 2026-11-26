"""skinPercent -tv sets a vertex to 100% joint2 on a bound 1x1 plane; query and deformed points."""
PARITY = {"issues": [20, 134], "tol": {}, "dump": ["skin"]}

import maya.cmds as cmds

plane = cmds.polyPlane(w=2, h=2, sx=1, sy=1)[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 0, -1))
sc = cmds.skinCluster(j1, j2, plane, toSelectedBones=True)[0]
cmds.skinPercent(sc, plane + ".vtx[0]", transformValue=[(j2, 1.0)])
out_w = cmds.skinPercent(sc, plane + ".vtx[0]", q=True, value=True)
cmds.move(0, 1, 0, j2, r=True)
