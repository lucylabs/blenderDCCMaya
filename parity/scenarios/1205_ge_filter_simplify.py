"""Graph Editor > Curves > Simplify Curve (filterCurve -filter simplify) on 20 noisy keys."""
PARITY = {'tol': {'out': 0.001}, 'skip': ['uvs'], 'menu': ['Graph Editor/Curves/Simplify Curve']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
vals = [0, 0.4, 1.1, 1.3, 2.2, 2.0, 3.1, 3.4, 4.6, 4.2, 5.0, 5.3, 6.4, 6.1, 7.0, 7.6, 8.2, 8.0, 9.1, 9.5]
for i, v in enumerate(vals):
    cmds.setKeyframe(c, attribute="translateX", t=i + 1, v=v)
cmds.filterCurve(c + ".translateX", filter="simplify", timeTolerance=0.05, tolerance=0.1)
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
