"""Maya ASCII: a cube mirrored with scale (-1, 1, 1) and moved, next to a group scaled (1, -2, 1) (scene of 316_io_negative_scale)"""
PARITY = {'skip': ['uvs'], 'dump': ['normals'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
cmds.move(2, 0, 0, a)
cmds.scale(-1, 1, 1, a)
b = cmds.polyCube()[0]
g = cmds.group(b, n="flipGrp")
cmds.move(-2, 0, 0, g)
cmds.scale(1, -2, 1, g)
cmds.select(clear=True)
