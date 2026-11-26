"""Fluids > Add/Edit Contents > With Curve (SetFluidAttrFromCurve, default options): a curve inside a container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Add/Edit Contents/With Curve']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
c = cmds.curve(n="path", d=1, p=[(-3, 0, 0), (3, 0, 0)])
cmds.select(c, ft)
mel.eval("SetFluidAttrFromCurve")
out_d = round(sum(cmds.getFluidAttr(fs, at="density", xi=i, yi=5, zi=5)[0] for i in range(10)), 4)
out_dm = cmds.getAttr(fs + ".densityMethod")
out_dg = cmds.getAttr(fs + ".densityGradient")
out_vm = cmds.getAttr(fs + ".velocityMethod")
out_tm = cmds.getAttr(fs + ".temperatureMethod")
