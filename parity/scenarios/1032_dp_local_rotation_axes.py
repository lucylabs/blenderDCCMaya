"""Display > Transform Display > Local Rotation Axes (toggle -localAxis) on a cube and a joint."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Transform Display/Local Rotation Axes']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
cmds.select(clear=True)
j = cmds.joint(n="j")
cmds.select(clear=True)
cmds.toggle(a, j, localAxis=True)
out_la = [cmds.getAttr(a + ".displayLocalAxis"), cmds.getAttr(j + ".displayLocalAxis")]
