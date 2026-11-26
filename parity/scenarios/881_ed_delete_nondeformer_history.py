"""Edit > Delete by Type > Non-Deformer History (bakePartialHistory -prePostDeformers) on a bevelled, clustered cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete by Type/Non-Deformer History'],
          'accepted': "UV count only: Maya's polyBevel3 leaves UV ids no face uses (38 ids, 16 used by the faces, as in "
                      "ours); Blender stores UVs per face corner and has no unused UVs. Every face's corner UVs are compared",
          'accepted_skip': {'face_uvs': {'boxShape': []}}}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyBevel3(c + ".e[0]", fraction=0.3)
cl = cmds.cluster(c + ".vtx[0:3]", n="clu")
cmds.move(0, 1, 0, cl[1])
cmds.bakePartialHistory(c, prePostDeformers=True)
out_bevel = cmds.ls(type="polyBevel3")
out_cluster = cmds.ls(type="cluster")
