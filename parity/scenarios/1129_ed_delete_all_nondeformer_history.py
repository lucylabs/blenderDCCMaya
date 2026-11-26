"""Edit > Delete All by Type > Non-Deformer History (BakeAllNonDefHistory): a bevelled cube with a cluster, and a smoothed sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Non-Deformer History']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", fraction=0.3)
cmds.cluster(c + ".vtx[0:3]", n="clu")
s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polySmooth(s)
cmds.select(clear=True)
mel.eval("BakeAllNonDefHistory")
out_hist_box = sorted(n for n in (cmds.listHistory(c) or []) if cmds.nodeType(n) not in ("transform", "mesh"))
out_hist_ball = sorted(n for n in (cmds.listHistory(s) or []) if cmds.nodeType(n) not in ("transform", "mesh"))
