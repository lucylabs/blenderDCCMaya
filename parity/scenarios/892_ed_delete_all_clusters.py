"""Edit > Delete All by Type > Clusters (DeleteAllClusters)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Clusters']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cl = cmds.cluster(c + ".vtx[0:3]")
cmds.move(0, 1, 0, cl[1])
mel.eval("DeleteAllClusters")
out_left = sorted(cmds.ls(dag=True, transforms=True))
