"""Mesh Display > Per Instance Sharing > Share Instances (ShareColorInstances) of an instanced cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Per Instance Sharing/Share Instances']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(b, rgb=(1, 0, 0), colorDisplayOption=True)
i = cmds.instance(b, n="boxInst")[0]
cmds.move(2, 0, 0, i)
cmds.select(i)
mel.eval("ShareColorInstances")
out_cs = cmds.polyColorSet(b, q=True, allColorSets=True)
out_ci = cmds.polyColorSet(b, q=True, currentColorSet=True)
out_sel = cmds.ls(sl=True)
