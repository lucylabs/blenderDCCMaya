"""UV Editor > UV Sets > Per Instance Sharing > Make Selected Instance Current (MakeUVInstanceCurrent)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['UV Editor/UV Sets/Per Instance Sharing/Make Selected Instance Current']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
i = cmds.instance(b, n="boxInst")[0]
cmds.move(2, 0, 0, i)
cmds.select(i)
mel.eval("MakeUVInstanceCurrent")
out_us = cmds.polyUVSet(b, q=True, currentUVSet=True)
out_sel = cmds.ls(sl=True)
