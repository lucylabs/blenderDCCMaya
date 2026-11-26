"""Edit > Duplicate Special (Number of copies 3, Translate 2 0 0: duplicate + move -r three times)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cur = b
for i in range(3):
    cur = cmds.duplicate(cur)[0]
    cmds.move(2, 0, 0, cur, r=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_x = [cmds.getAttr(n + ".tx") for n in out_t]
