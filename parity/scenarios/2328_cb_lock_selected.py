"""Channel Box > Edit > Lock Selected (setAttr -lock on translateX / Y): setAttr then fails."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Channel Box/Edit/Lock Selected']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.select(b)
for at in ("tx", "ty"):
    cmds.setAttr(b + "." + at, lock=True)
try:
    cmds.setAttr(b + ".tx", 4)
    out_err = False
except RuntimeError:
    out_err = True
out_l = [cmds.getAttr(b + "." + at, lock=True) for at in ("tx", "ty", "tz")]
