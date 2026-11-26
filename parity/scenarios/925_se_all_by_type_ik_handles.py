"""Select > All by Type > IK Handles (SelectAllIKHandles)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Select/All by Type/IK Handles']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
cmds.joint(p=(0, 2, 1))
j3 = cmds.joint(p=(0, 4, 0))
cmds.ikHandle(sj=j1, ee=j3, n="ikh")
cmds.polyCube(n="box")
cmds.select(clear=True)
mel.eval("SelectAllIKHandles")
out_sel = sorted(n for n in cmds.ls(sl=True) if n not in ("persp", "top", "front", "side"))
