"""Deform > Display Intermediate Objects (DisplayIntermediateObjects) on a cube with a bend deformer."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Display Intermediate Objects']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.nonLinear(b, type="bend")
cmds.select(b)
mel.eval("DisplayIntermediateObjects")
out_io = {s: cmds.getAttr(s + ".intermediateObject") for s in sorted(cmds.listRelatives(b, shapes=True))}
out_sel = cmds.ls(sl=True)
