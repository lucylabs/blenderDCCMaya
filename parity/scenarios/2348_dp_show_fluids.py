"""Display > Show > Fluids (ShowFluids): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Fluids']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("create3DFluid 5 5 5 5 5 5")
tr = cmds.listRelatives(cmds.ls(type="fluidShape"), parent=True)
mel.eval("HideFluids")
mel.eval("ShowFluids")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
