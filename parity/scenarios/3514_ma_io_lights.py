"""Maya ASCII: point, spot (cone 50) and directional lights with intensity and colour, placed and rotated (scene of 314_io_lights)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

p = cmds.pointLight(intensity=2, rgb=(1, 0.5, 0.25))
cmds.move(0, 5, 0, cmds.listRelatives(p, parent=True)[0])
s = cmds.spotLight(intensity=1.5, coneAngle=50, rgb=(0.2, 0.4, 1))
st = cmds.listRelatives(s, parent=True)[0]
cmds.move(4, 6, 2, st)
cmds.rotate(-60, 30, 0, st)
d = cmds.directionalLight(intensity=0.8)
cmds.rotate(-45, -30, 0, cmds.listRelatives(d, parent=True)[0])
cmds.select(clear=True)
