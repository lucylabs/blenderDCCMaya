"""Mesh Tools > Cut Faces (polyCut -pc 0 0.2 0 -ro 0 0 20) through a cube: faces split, nothing deleted."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
out_node = cmds.polyCut(m, pc=(0, 0.2, 0), ro=(0, 0, 20), ch=True)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
