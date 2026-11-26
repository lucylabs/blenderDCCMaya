"""Hypershade > Edit > Delete All by Type > Bake Sets (HypershadeDeleteAllBakeSets)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete All by Type/Bake Sets']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.select(b)
mel.eval("AssignNewSet")
mel.eval("HypershadeDeleteAllBakeSets")
out_bs = cmds.ls(type="bakeSet")
