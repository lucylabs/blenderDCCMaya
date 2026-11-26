"""Maya ASCII: six cubes rotated (30, 45, 60) in each rotate order (xyz ... zyx) (scene of 306_io_rotate_orders)"""
PARITY = {'skip': ['uvs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

for i, ro in enumerate(["xyz", "yzx", "zxy", "xzy", "yxz", "zyx"]):
    c = cmds.polyCube(n="ro_%s" % ro)[0]
    cmds.setAttr(c + ".rotateOrder", i)
    cmds.move(i * 2, 0, 0, c)
    cmds.rotate(30, 45, 60, c)
cmds.select(clear=True)
