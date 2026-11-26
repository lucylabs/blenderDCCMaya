"""Deform > Sculpt (sculpt, defaults) on a sphere; the sculpt sphere moved into the mesh: deformed positions."""
PARITY = {"limit": "Maya's Sculpt (stretch) mapping is not identified (probes/p54, p60, a62, a63): with the default sculptor (radius 1, maxDisplacement 1) moved 0.3-5 cm every one of the 86 sphere points lands at exactly radius + maxDisplacement from the sculptor centre, even points 3.5 cm outside it; the y/z ratio of each point is kept but its x part follows no ray / sphere-intersection model tested; a sculptor scaled 0.5 moves nothing at its centre and only x components when moved. The kit keeps its documented stretch / flip / project model (command default maximumDisplacement now 1 like Maya)", "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polySphere(r=1, sx=12, sy=8, n="s")[0]
out_sculpt = cmds.sculpt(s)
cmds.move(0.8, 0, 0, out_sculpt[1])
out_bbox = cmds.exactWorldBoundingBox(s)
