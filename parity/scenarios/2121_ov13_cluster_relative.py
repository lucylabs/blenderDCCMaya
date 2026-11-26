"""Deform > Cluster (cluster -relative) on a parented cube, parent then moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Cluster']}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
g = cmds.group(b, n="grp")
cl, hd = cmds.cluster(b + ".vtx[0:5]", relative=True)
cmds.parent(hd, g)
cmds.move(2, 0, 0, g, r=True)
cmds.move(0, 1, 0, hd, r=True)
