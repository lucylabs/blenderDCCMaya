"""Deform > Prune Membership > Cluster (cluster -e -pr): zero-weight points dropped, handle then moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Prune Membership/Cluster']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cl, hd = cmds.cluster(c)
cmds.percent(cl, c + ".vtx[0:3]", v=0.0)
cmds.cluster(cl, e=True, pr=True)
cmds.move(0, 1, 0, hd, r=True)
out_n = cmds.polyEvaluate(c, v=True)
