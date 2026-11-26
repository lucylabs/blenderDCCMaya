"""Edit > Delete All by Type > Fluids (DeleteAllFluids) after a 3D fluid container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Fluids']}

import maya.cmds as cmds
import maya.mel as mel

fl = mel.eval("create3DFluid 5 5 5 5 5 5")
cmds.select(clear=True)
mel.eval("DeleteAllFluids")
out_f = cmds.ls(type="fluidShape")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
