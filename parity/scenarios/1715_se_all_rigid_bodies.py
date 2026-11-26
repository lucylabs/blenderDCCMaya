"""Select > All by Type > Rigid Bodies (SelectAllRigidBodies)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/Rigid Bodies']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(clear=True)
mel.eval("SelectAllRigidBodies")
out_sel = sorted(cmds.ls(sl=True))
