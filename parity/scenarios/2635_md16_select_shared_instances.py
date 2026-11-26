"""Mesh Display > Per Instance Sharing > Select Shared Instances (SelectSharedColorInstances)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Per Instance Sharing/Select Shared Instances']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.polyColorPerVertex(b, rgb=(1, 0, 0), colorDisplayOption=True)
i = cmds.instance(b, n="boxInst")[0]
cmds.move(2, 0, 0, i)
cmds.select(b)
mel.eval("SelectSharedColorInstances")
out_sel = cmds.ls(sl=True)
