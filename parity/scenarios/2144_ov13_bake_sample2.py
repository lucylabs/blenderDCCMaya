"""Key > Bake Simulation (bakeResults -sampleBy 2 -time 1:10) of a constrained cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Bake Simulation']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
l = cmds.spaceLocator(n="drv")[0]
cmds.setKeyframe(l, at="ty", t=1, v=0)
cmds.setKeyframe(l, at="ty", t=10, v=9)
cmds.pointConstraint(l, b)
cmds.bakeResults(b, t=(1, 10), sampleBy=2, simulation=True, attribute=["ty"])
out_k = cmds.keyframe(b + ".ty", q=True, timeChange=True)
