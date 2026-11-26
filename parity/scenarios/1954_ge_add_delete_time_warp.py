"""Graph Editor > Edit > Scene Time Warp > Add / Delete Scene Time Warp (AddTimeWarp, DeleteTimeWarp)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Scene Time Warp/Add Scene Time Warp', 'Graph Editor/Edit/Scene Time Warp/Delete Scene Time Warp']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
out_added = cmds.getAttr("time1.enableTimewarp")
mel.eval("DeleteTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
