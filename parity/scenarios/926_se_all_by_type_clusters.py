"""Select > All by Type > Clusters (SelectAllClusters)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Clusters']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.cluster(c + ".vtx[0:3]", n="clu")
cmds.select(clear=True)
mel.eval("SelectAllClusters")
out_sel = sorted(n for n in cmds.ls(sl=True) if n not in ("persp", "top", "front", "side"))
