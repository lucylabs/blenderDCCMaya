"""Edit > Duplicate Special, Duplicate Input Connections (duplicate -rr -ic) on a keyed cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
d = cmds.duplicate(c, rr=True, ic=True)
out_d = d
out_conn = cmds.listConnections(d[0] + ".translateX")
out_x5 = cmds.getAttr(d[0] + ".translateX", time=5)
