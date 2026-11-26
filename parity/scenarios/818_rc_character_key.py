"""setKeyframe on the character set at 1 and 10 (box moved): every member channel keyed."""
PARITY = {"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"], "accepted": "Evaluation timing: Maya leaves box.translateX at 5 after the key at 10 until the time changes; Blender evaluates animation at once (frame 1 = 0). Keys and query results are compared; the box's live values are taken as ours", "accepted_skip": {"unevaluated": ["box"]}}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]

cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
cmds.setKeyframe("hero", t=1)
cmds.move(5, 0, 0, c)
cmds.setKeyframe("hero", t=10)
out_curves = len(cmds.keyframe(c, q=True, name=True) or [])
out_tx = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
out_times = cmds.keyframe(c, attribute="rotateZ", q=True, timeChange=True)
