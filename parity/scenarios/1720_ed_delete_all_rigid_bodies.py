"""Edit > Delete All by Type > Rigid Bodies (DeleteAllRigidBodies)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Rigid Bodies']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
mel.eval("DeleteAllRigidBodies")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_n = [len(cmds.ls(type=t)) for t in ("particle", "nParticle", "nCloth", "nRigid", "rigidBody")]
