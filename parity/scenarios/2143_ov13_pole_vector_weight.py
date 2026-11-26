"""Constrain > Pole Vector (poleVectorConstraint) on an RP IK chain, locator moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Pole Vector']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 1), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, solver="ikRPsolver")[0]
loc = cmds.spaceLocator(n="pv")[0]
cmds.move(4, 3, 0, loc)
cmds.poleVectorConstraint(loc, h)
out_p = cmds.xform(j2, q=True, ws=True, t=True)
