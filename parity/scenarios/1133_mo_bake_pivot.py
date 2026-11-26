"""Modify > Bake Pivot (BakeCustomPivot) on a rotated cube whose pivot was moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Bake Pivot']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.rotate(0, 30, 0, c)
cmds.xform(c, ws=True, pivots=(1, 0.5, 0))
cmds.select(c)
mel.eval("BakeCustomPivot")
out_rp = cmds.xform(c, q=True, ws=True, rotatePivot=True)
