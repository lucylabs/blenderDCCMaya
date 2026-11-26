"""Edit Mesh > Edit Edge Flow (polyEditEdgeFlow, adjustEdgeFlow 1) on the middle loop of a 6-row sphere."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polyCylinder(r=1, h=2, sx=8, sy=2, n="c")[0]
cmds.scale(1.5, 1, 1.5, s + ".vtx[0:7]", s + ".vtx[16:23]", relative=True)
loop = ["%s.e[%d]" % (s, i) for i in range(8, 16)]
out_node = cmds.polyEditEdgeFlow(loop, adjustEdgeFlow=1, ch=1)
out_pt = cmds.pointPosition(s + ".vtx[8]", world=True)
