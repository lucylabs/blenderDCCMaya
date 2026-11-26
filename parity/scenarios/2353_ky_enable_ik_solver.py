"""Key > IK/FK Keys > Enable IK Solver (ikSystem -solve off, then on) with an IK chain."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/IK/FK Keys/Enable IK Solver']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(1, 3, 0), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3)[0]
cmds.ikSystem(e=True, sol=False)
cmds.move(2, 4, 0, h)
out_off = cmds.ikSystem(q=True, sol=True)
cmds.ikSystem(e=True, sol=True)
out_on = cmds.ikSystem(q=True, sol=True)
