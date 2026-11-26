"""Edit Mesh > Bridge, Bridge Offset 1 (polyBridgeEdge -bridgeOffset 1 -divisions 1) across an 8-sided cylinder's gap."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bridge']}

import maya.cmds as cmds

m = cmds.polyCylinder(sx=8, sy=3, h=6, n="cyl")[0]
cmds.delete(m + ".f[8:15]")
cmds.polyBridgeEdge(m + ".e[8:15]", m + ".e[16:23]", divisions=1, bridgeOffset=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
