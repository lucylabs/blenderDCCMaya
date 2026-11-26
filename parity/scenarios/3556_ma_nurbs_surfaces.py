"""Maya ASCII: NURBS surfaces: nurbsPlane and sphere with history, a plane and a periodic sphere without (nurbsSurface .cc data)"""
PARITY = {'dump': ['nurbs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.nurbsPlane(n="np", u=2, v=3, w=2, lr=1.5)
cmds.sphere(n="ns", r=2, s=6, nsp=4)
cmds.move(4, 0, 0, "ns")
cmds.nurbsPlane(n="npc", u=1, v=2, w=2, ax=(0, 1, 0), ch=False)
cmds.move(0, 3, 0, "npc")
cmds.sphere(n="nsc", s=4, nsp=2, ch=False)
cmds.move(-4, 0, 0, "nsc")
cmds.select(clear=True)
