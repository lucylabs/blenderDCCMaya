"""Fields/Solvers > Volume Curve (CreateCurveField) along a selected curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Volume Curve']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 2, 0), (2, 0, 0), (3, 2, 0)])
cmds.select(c)
mel.eval("CreateCurveField")
out_f = cmds.ls(type="volumeAxisField")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
