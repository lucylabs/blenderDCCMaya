"""nCloth > Create nCloth (nClothCreate) on a 4x4 plane: nCloth1, nucleus1, the output mesh."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Create nCloth']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
out_c = cmds.ls(type="nCloth")
out_nu = cmds.ls(type="nucleus")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_sh = sorted((s, cmds.getAttr(s + ".intermediateObject")) for s in cmds.listRelatives(pl, shapes=True))
out_space = cmds.getAttr(cs + ".localSpaceOutput")
