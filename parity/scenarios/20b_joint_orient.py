"""joint chain then joint -e -oj xyz -sao yup -ch -zso (Orient Joint): joint orients and world positions."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 5, 0))
j3 = cmds.joint(p=(0, 10, 3))
cmds.joint(j1, e=True, oj="xyz", sao="yup", ch=True, zso=True)
out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in (j1, j2, j3)]
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
