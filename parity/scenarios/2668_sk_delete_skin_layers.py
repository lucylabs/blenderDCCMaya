"""Skin > Delete Skin Layers (DeleteSkinLayers) after Initialize Skin Layers."""
PARITY = {'tol': {'out': 0.001}, 'skip': ['uvs'], 'menu': ['Skin/Delete Skin Layers']}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(n="arm", h=4, sy=4)[0]
cmds.select(clear=True)
j1 = cmds.joint(n="j1", p=(0, -2, 0))
j2 = cmds.joint(n="j2", p=(0, 0, 0))
j3 = cmds.joint(n="j3", p=(0, 2, 0))
sc0 = cmds.skinCluster(j1, m, toSelectedBones=False)[0]
cmds.loadPlugin("ngSkinTools2", quiet=True)
cmds.select(m)
mel.eval("InitSkinLayers") if mel.eval('exists "InitSkinLayers"') else None
cmds.select(m)
mel.eval("DeleteSkinLayers")
out_dn = sorted(cmds.ls(type="ngst2SkinLayerData"))
sc = cmds.ls(type="skinCluster")
out_sc = sc
out_w = [[round(w, 4) for w in cmds.skinPercent(sc[0], m + ".vtx[%d]" % i, q=True, value=True)] for i in (0, 12, 22)] if sc else None
