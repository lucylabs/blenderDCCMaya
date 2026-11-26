"""Key > Scene Time Warp > Delete Scene Time Warp (DeleteTimeWarp) after adding one."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Scene Time Warp/Delete Scene Time Warp']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
mel.eval("DeleteTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
