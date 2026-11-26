"""Key > Set Breakdown (setKeyframe -breakdown) at frame 5 between two keys."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Set Breakdown Key']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=10, v=10)
cmds.setKeyframe(b, at="tx", t=5, v=8, breakdown=True)
out_bd = cmds.keyframe(b + ".tx", q=True, breakdown=True)
