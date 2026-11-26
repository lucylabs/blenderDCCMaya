"""nHair > Modify Curves > Scale Curvature (ScaleCurvature, default options) of a selected NURBS curve."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['nHair/Modify Curves/Scale Curvature']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0.4, 3, -0.2), (0, 4, 0)])
cmds.select(c)
mel.eval("ScaleCurvature")
out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(c + ".cv[*]")]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
