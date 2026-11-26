"""Deform > Hide Intermediate Objects (HideIntermediateObjects) after Display Intermediate Objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Hide Intermediate Objects']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.nonLinear(b, type="bend")
cmds.select(b)
mel.eval("DisplayIntermediateObjects")
cmds.select(b)
mel.eval("HideIntermediateObjects")
out_io = {s: cmds.getAttr(s + ".intermediateObject") for s in sorted(cmds.listRelatives(b, shapes=True))}
