"""File interop: a locator and an empty group (moved / rotated) beside a cube: non-mesh transforms."""
PARITY = {'import': ['fbx', 'abc'], 'reexport': ['fbx'], 'skip': ['uvs']}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(1, 2, 3, loc)
cmds.rotate(10, 20, 30, loc)
grp = cmds.group(empty=True, n="emptyGrp")
cmds.move(-1, 0, 2, grp)
cube = cmds.polyCube()[0]
cmds.parent(cube, grp)
cmds.select(clear=True)
