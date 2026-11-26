"""Fluids > Extend Fluid (ExtendFluid, default options) of a selected 3D container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Extend Fluid']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
cmds.select(ft)
mel.eval("ExtendFluid")
out_res = cmds.getAttr(fs + ".resolution")[0]
out_size = cmds.getAttr(fs + ".dimensions")[0]
