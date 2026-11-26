"""joint -p at three positions (a chain, nothing selected first): names, world positions, orientations."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 5, 0))
j3 = cmds.joint(p=(0, 10, 3))
out_names = [j1, j2, j3]
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in (j1, j2, j3)]
out_t = [cmds.getAttr(j + ".translate")[0] for j in (j1, j2, j3)]
