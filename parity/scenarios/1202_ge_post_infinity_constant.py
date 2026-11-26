"""Graph Editor > Curves > Post Infinity > Constant after Post Infinity > Linear."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Post Infinity/Constant']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (8, 10), (16, 10.5), (24, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.setInfinity(c, attribute="translateX", postInfinite="linear")
cmds.setInfinity(c, attribute="translateX", postInfinite="constant")
out_samples = [cmds.getAttr(c + ".translateX", time=t) for t in (-30, -10, -2, 27, 35, 50)]
