"""Edit > Delete All by Type > nRigids (DeleteAllNRigids)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/nRigids']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
pl = cmds.polyPlane(n="cloth", sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("createNCloth 0")
cmds.select(c)
mel.eval("makeCollideNCloth")
mel.eval("DeleteAllNRigids")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_n = [len(cmds.ls(type=t)) for t in ("particle", "nParticle", "nCloth", "nRigid", "rigidBody")]
