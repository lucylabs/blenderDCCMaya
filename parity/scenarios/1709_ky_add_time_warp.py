"""Key > Scene Time Warp > Add Scene Time Warp (AddTimeWarp) on a keyed cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Scene Time Warp/Add Scene Time Warp']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
mel.eval("AddTimeWarp")
out_en = cmds.getAttr("time1.enableTimewarp")
out_curve = cmds.listConnections("time1.timewarpIn_Raw") or cmds.listConnections("time1", type="animCurve")
