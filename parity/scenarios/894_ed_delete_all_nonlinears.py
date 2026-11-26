"""Edit > Delete All by Type > Nonlinears (DeleteAllNonLinearDeformers)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Nonlinears']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCylinder(n="cyl", h=4, sy=8)[0]
cmds.nonLinear(c, type="bend", curvature=45)
mel.eval("DeleteAllNonLinearDeformers")
out_left = sorted(cmds.ls(dag=True, transforms=True))
