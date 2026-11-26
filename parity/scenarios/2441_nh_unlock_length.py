"""nHair > Modify Curves > Unlock Length (UnlockCurveLength) after Lock Length on a curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Modify Curves/Unlock Length', 'nHair/Modify Curves/Lock Length']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="strand", d=3, p=[(0, 0, 0), (0.5, 1, 0), (-0.5, 2, 0.3), (0.4, 3, -0.2), (0, 4, 0)])
cmds.select(c)
mel.eval("LockCurveLength")
mel.eval("UnlockCurveLength")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_attrs = sorted(a for a in (cmds.listAttr(c, userDefined=True) or []))
