"""Maya ASCII: NURBS curves (curve -d 3, circle history), a locator with a local position, a group with a pivot"""
PARITY = {'dump': ['nurbs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0), (5, 1, 1)], n="arc")
cmds.circle(nr=(0, 1, 0), r=2, s=12, n="hoop")
cmds.move(0, 3, 0, "hoop")
cmds.spaceLocator(n="loc")
cmds.move(1, 2, 3, "loc")
g = cmds.group("arc", "loc", n="rig")
cmds.xform(g, piv=(1, 0, 0))
cmds.rotate(0, 45, 0, g)
cmds.select(clear=True)
