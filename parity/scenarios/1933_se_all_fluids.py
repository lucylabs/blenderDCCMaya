"""Select > All by Type > Fluids (SelectAllFluids) after a 3D fluid container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Fluids']}

import maya.cmds as cmds
import maya.mel as mel

fl = mel.eval("create3DFluid 5 5 5 5 5 5")
cmds.select(clear=True)
mel.eval("SelectAllFluids")
out_sel = sorted(cmds.ls(sl=True))
