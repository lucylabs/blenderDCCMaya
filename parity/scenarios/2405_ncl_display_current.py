"""nCloth > Display Current Mesh (nClothDisplayCurrentMesh) after Display Input Mesh."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Display Current Mesh']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("nClothDisplayInputMesh")
mel.eval("nClothDisplayCurrentMesh")
out_sh = sorted((s, cmds.getAttr(s + ".intermediateObject")) for s in cmds.listRelatives(pl, shapes=True))
out_v = sorted((s, cmds.getAttr(s + ".visibility")) for s in cmds.listRelatives(pl, shapes=True))
