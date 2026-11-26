"""Fields/Solvers > Connect to Time (ConnectToTime) of a selected particle object."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Connect to Time']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="pts")[0]
ps = cmds.listRelatives(pt, shapes=True)[0]
cmds.disconnectAttr("time1.outTime", ps + ".currentTime")
cmds.select(pt)
mel.eval("ConnectToTime")
out_c = cmds.listConnections(ps + ".currentTime", source=True, destination=False)
