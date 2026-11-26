"""Key > Bake Simulation variant: sparseAnimCurveBake on a constrained cube whose tz never changes (no tz curve keys
beyond the first / static removed)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateX", t=5, v=4)
cube = cmds.polyCube()[0]
con = cmds.pointConstraint(loc, cube)[0]
cmds.bakeResults(cube, t=(1, 5), simulation=True, sparseAnimCurveBake=True, attribute=["tx", "tz"])
cmds.delete(con)
out_tx = cmds.keyframe(cube, attribute="translateX", q=True, keyframeCount=True)
out_tz = cmds.keyframe(cube, attribute="translateZ", q=True, keyframeCount=True)
