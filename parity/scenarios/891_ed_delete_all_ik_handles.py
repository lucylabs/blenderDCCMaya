"""Edit > Delete All by Type > IK Handles (DeleteAllIKHandles)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/IK Handles']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
cmds.joint(p=(0, 2, 1))
j3 = cmds.joint(p=(0, 4, 0))
cmds.ikHandle(sj=j1, ee=j3)
mel.eval("DeleteAllIKHandles")
out_left = sorted(cmds.ls(dag=True, transforms=True))
