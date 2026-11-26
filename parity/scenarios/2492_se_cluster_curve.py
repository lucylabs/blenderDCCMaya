"""Select > Cluster Curve (ClusterCurve) of a selected 4-CV curve: one cluster per CV."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/Cluster Curve']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("ClusterCurve")
out_cl = sorted(cmds.ls(type="cluster"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
