"""Graph Editor > Curves > Pre Infinity > Cycle with Offset (cycleRelative)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Pre Infinity/Cycle with Offset']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.setInfinity(c, attribute="translateX", preInfinite="cycleRelative")
out_samples = [cmds.getAttr(c + ".translateX", time=t) for t in (-30, -10, -2, 27, 35, 50)]
