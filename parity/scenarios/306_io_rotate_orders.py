"""File interop: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx)."""
PARITY = {'import': ['fbx', 'abc'], 'reexport': ['fbx', 'abc'], 'skip': ['uvs']}

import maya.cmds as cmds

for i, ro in enumerate(["xyz", "yzx", "zxy", "xzy", "yxz", "zyx"]):
    c = cmds.polyCube(n="ro_%s" % ro)[0]
    cmds.setAttr(c + ".rotateOrder", i)
    cmds.move(i * 2, 0, 0, c)
    cmds.rotate(30, 45, 60, c)
cmds.select(clear=True)
