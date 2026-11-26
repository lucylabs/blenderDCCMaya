"""Key > Scene Time Warp > Enable Scene Time Warp (EnableTimeWarp) toggled off after adding one."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Scene Time Warp/Enable Scene Time Warp', 'Graph Editor/Edit/Scene Time Warp/Enable Scene Time Warp']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
mel.eval("EnableTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
