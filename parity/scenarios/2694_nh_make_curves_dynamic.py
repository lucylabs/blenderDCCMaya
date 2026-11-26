"""nHair > Make Selected Curves Dynamic (MakeCurvesDynamic, default options) of a selected curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Make Selected Curves Dynamic']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0, 3, 0)])
cmds.select(c)
mel.eval("MakeCurvesDynamic")
out_hs = cmds.ls(type="hairSystem")
out_f = len(cmds.ls(type="follicle"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
