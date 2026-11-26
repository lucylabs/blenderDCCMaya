"""Drawing overrides on a joint chain's root and on a curve shape (overrideEnabled + overrideColor 17 on the shape),
values read back from transform and shape."""
PARITY = {"tol": {}}

import maya.cmds as cmds

crv = cmds.circle(n="ctrl", nr=(0, 1, 0))[0]
shp = cmds.listRelatives(crv, shapes=True)[0]
cmds.setAttr(shp + ".overrideEnabled", 1)
cmds.setAttr(shp + ".overrideColor", 17)
out_shape = [shp, cmds.getAttr(shp + ".overrideEnabled"), cmds.getAttr(shp + ".overrideColor")]
out_xform = [cmds.getAttr(crv + ".overrideEnabled"), cmds.getAttr(crv + ".overrideColor")]
