"""Key > Scene Time Warp > Select Scene Time Warp (SelectTimeWarp) after adding one."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Scene Time Warp/Select Scene Time Warp', 'Graph Editor/Edit/Scene Time Warp/Select Scene Time Warp']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
cmds.select(clear=True)
mel.eval("SelectTimeWarp")
out_sel = cmds.ls(sl=True)
