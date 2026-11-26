"""Display > Show > nRigids (ShowNRigids): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/nRigids']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("nClothMakeCollide")
mel.eval("HideNRigids")
mel.eval("ShowNRigids")
out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))
