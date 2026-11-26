"""Edit > Delete All by Type > Joints (DeleteAllJoints)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Joints']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
cmds.joint(p=(0, 0, 0))
cmds.joint(p=(0, 2, 0))
cmds.select(clear=True)
cmds.polyCube(n="box")
mel.eval("DeleteAllJoints")
out_left = sorted(cmds.ls(dag=True, transforms=True))
