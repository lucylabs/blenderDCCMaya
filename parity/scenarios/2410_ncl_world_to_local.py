"""nCloth > Convert nCloth Output Space > World Space -> Local Space (nClothWorldToLocal)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert nCloth Output Space/World Space -> Local Space']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("nClothLocalToWorld")
cmds.select(pl)
mel.eval("nClothWorldToLocal")
out_space = cmds.getAttr(cs + ".localSpaceOutput")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
