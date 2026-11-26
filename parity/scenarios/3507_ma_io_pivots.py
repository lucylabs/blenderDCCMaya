"""Maya ASCII: a cube with a moved rotate / scale pivot (xform -piv) then rotated and scaled (scene of 307_io_pivots)"""
PARITY = {'skip': ['uvs'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.move(2, 0, 0, cube)
cmds.xform(cube, ws=True, piv=(2.5, -0.5, 0.5))
cmds.rotate(0, 0, 45, cube)
cmds.scale(1.5, 1.5, 1.5, cube)
cmds.select(clear=True)
