"""Modify > Evaluate Nodes > Fluids off (DisableFluids), then on again (EnableFluids): node state."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Evaluate Nodes/Fluids']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("create3DFluid 5 5 5 5 5 5")
n = cmds.ls(type="fluidShape")[0]
mel.eval("DisableFluids")
out_off = cmds.getAttr(n + ".nodeState")
mel.eval("EnableFluids")
out_on = cmds.getAttr(n + ".nodeState")
