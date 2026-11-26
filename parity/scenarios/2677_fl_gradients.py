"""Fluids > Add/Edit Contents > Gradients (FluidGradients, default options) of a selected 3D container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add/Edit Contents/Gradients']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
cmds.select(ft)
mel.eval("FluidGradients")
out_dm = cmds.getAttr(fs + ".densityMethod")
out_dg = cmds.getAttr(fs + ".densityGradient")
out_vm = cmds.getAttr(fs + ".velocityMethod")
out_tm = cmds.getAttr(fs + ".temperatureMethod")
