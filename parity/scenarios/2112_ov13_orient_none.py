"""Skeleton > Orient Joint (Orient to World: joint -e -oj none -ch) of a three-joint chain."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skeleton/Orient Joint']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 1), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
cmds.joint(j1, e=True, oj="xyz", sao="yup", ch=True)
cmds.joint(j1, e=True, oj="none", ch=True, zso=True)
out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in (j1, j2, j3)]
