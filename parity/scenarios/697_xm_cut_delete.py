"""polyCut -df 1 (delete cut faces) through a cube at y 0.1 rotated 90 about X (cut plane faces Y)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyCut(m, pc=(0, 0.1, 0), ro=(90, 0, 0), df=True)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
