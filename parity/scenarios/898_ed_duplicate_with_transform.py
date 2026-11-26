"""Edit > Duplicate with Transform (duplicate -smartTransform) repeated: copies step by the same offset."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Duplicate with Transform']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
d1 = cmds.duplicate(c)[0]
cmds.move(2, 0, 0, d1, relative=True)
cmds.rotate(0, 15, 0, d1, relative=True)
cmds.select(d1)
d2 = cmds.duplicate(smartTransform=True)[0]
d3 = cmds.duplicate(smartTransform=True)[0]
out_names = [d1, d2, d3]
