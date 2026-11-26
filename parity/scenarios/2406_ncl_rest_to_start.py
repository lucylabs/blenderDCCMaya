"""nCloth > Rest Shape > Set Rest To Start Shape (nClothRestToInputStart)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Rest Shape/Set Rest To Start Shape']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("nClothRestToInputStart")
out_rest = cmds.listConnections(cs + ".restShapeMesh", source=True, destination=False, shapes=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
