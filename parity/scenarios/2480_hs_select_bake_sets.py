"""Hypershade > Edit > Select All by Type > Bake Sets (HypershadeSelectBakeSets)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Select All by Type/Bake Sets']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.select(b)
mel.eval("AssignNewSet")
cmds.select(clear=True)
mel.eval("HypershadeSelectBakeSets")
out_sel = sorted(cmds.ls(sl=True))
