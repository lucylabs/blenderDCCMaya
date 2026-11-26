"""Edit Mesh > Split Mesh with Projected Curve (polySplitCtx2 / SplitMeshWithProjectedCurve) along a projected circle."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Edit Mesh/Split Mesh with Projected Curve']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="p", w=4, h=4, sx=4, sy=4)[0]
c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
pc = cmds.polyProjectCurve(p, c, direction=(0, -1, 0), ch=True)
cmds.select(p, cmds.listRelatives(pc[0], children=True)[0] if cmds.listRelatives(pc[0], children=True) else pc[0])
mel.eval("SplitMeshWithProjectedCurve")
out_counts = cmds.polyEvaluate(p, v=True, f=True)
