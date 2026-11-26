"""Skin > Interactive Bind Skin (InteractiveBindSkin, default options): the joints, then the mesh."""
PARITY = {'tol': {'out': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Interactive Bind Skin'],
          'limit': "weights only: Maya weighs by its interactive capsule volumes (skinBinding node; radii and falloff "
                   "curve set by its own tool, not in the public docs: 0.0794 on j1 at 1 cm from the bone, unnormalized); "
                   "the kit binds by closest distance. skinCluster, bindMethod 0, history and selection match"}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]
cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, -2, 0))
j2 = cmds.joint(n="j2", p=(0, 0, 0))
j3 = cmds.joint(n="j3", p=(0, 2, 0))
cmds.select(j1, m)
mel.eval("InteractiveBindSkin")
sc = cmds.ls(type="skinCluster")
out_sc = sc
out_w = [[round(w, 4) for w in cmds.skinPercent(sc[0], m + ".vtx[%d]" % i, q=True, value=True)] for i in (0, 12, 22)] if sc else None
out_bm = [cmds.getAttr(s + ".bindMethod") for s in sc]
