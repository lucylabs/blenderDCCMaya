"""Key > Set Driven Key > Go to Next (GoToNextDrivenKey) from driver value 2."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Set Driven Key/Go to Next']}

import maya.cmds as cmds
import maya.mel as mel

drv = cmds.polyCube(n="drv")[0]
dvn = cmds.polyCube(n="dvn")[0]
for x, y in ((0, 0), (5, 2), (10, 6)):
    cmds.setDrivenKeyframe(dvn + ".translateY", currentDriver=drv + ".translateX", driverValue=x, value=y)
cmds.setAttr(drv + ".translateX", 2)
cmds.select(dvn)
mel.eval("GoToNextDrivenKey")
out_x = cmds.getAttr(drv + ".translateX")
out_y = cmds.getAttr(dvn + ".translateY")
