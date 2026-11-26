"""nCloth > Create Passive Collider (nClothMakeCollide) on a cube next to a cloth."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Create Passive Collider']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("nClothMakeCollide")
out_r = cmds.ls(type="nRigid")
out_c = cmds.ls(type="nCloth")
out_nu = cmds.ls(type="nucleus")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
