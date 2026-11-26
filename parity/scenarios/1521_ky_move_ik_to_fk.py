"""Key > IK/FK Keys > Move IK to FK (MoveIKtoFK): the handle snapped to the FK chain end."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/IK/FK Keys/Move IK to FK']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 1), n="j2")
j3 = cmds.joint(p=(0, 8, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, n="ik1")[0]
cmds.setAttr(h + ".ikBlend", 0)
cmds.setAttr(j1 + ".rotateZ", 20)
cmds.select(h)
mel.eval("MoveIKtoFK")
out_h = [round(v, 4) for v in cmds.xform(h, q=True, ws=True, t=True)]
